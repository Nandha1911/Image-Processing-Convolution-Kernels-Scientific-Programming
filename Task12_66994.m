%% Image processing 


%%Manual to run this program
fprintf(['1.The first step of this program is to write the',...
         ' respective image name with file format(pgm)(for example : 512.pgm)\n',...
         '\n',...
         '2.After giving input of image name,enter the number of times to use',...
         'the respective filters(Gauss blur,edge detection and sharpen',...
         'by giving positive integer values.If the particular filter not needed\n',...
         'for the image processing,then input value 0\n',...
         '\n',...
         '3.After the processed image has been displayed,a question will be asked',...
         'whether to save the file or not.If the input given is yes then type the\n',...
         'name along with file format(pgm)(for example :512_Gauss.pgm\n']);
fprintf('\n');
%% Read the image
% IM is a 512 x 512 matrix of classe uint8. 
% Give the file name with file format(512.pgm)
bb=input('Please select the image file that want to be processed : \n','s');
IM = imread(bb,'pgm');
AM=double(IM);
%%
%%Input
i=0;
j=0;
k=0;
g=input("Enter the number of times to run gauss filter :\n");
e=input("Enter the number of times to run edgedetection filter :\n");
s=input("Enter the number of times to run sharpen filter :\n");
%% Filter kernels
[m,n]=size(AM);
Ed = [0,-1,0;-1,4,-1;0,-1,0];    %Edge detection filter
Gd = [1/16,2/16,1/16;2/16,4/16,2/16;1/16,2/16,1/16]; %Gauss blur filter
Sh = [0,-1,0;-1,5,-1;0,-1,0];    %Sharpen filter

%The original image is stored in variable result to apply into the filters 
result=AM;
result=padarray(result,[1 1],"replicate","both");
[m,n]=size(result);
%%
%%Gauss blur
%This while loop will run g(user input) number of times to run the Gauss blur filter 
%Convolution operation for Gauss blur    
while i<g    
      IM_Gaussblur=result;
   for a=1:m-2
     for b=1:n-2
            acc=IM_Gaussblur(a:a+2,b:b+2); % a 3*3 matrix will be saved in acc variable
            res=acc.*Gd;   %acc variable will make element wise multiplication with Gauss blur filter
            antwort=sum(sum(res)); %sum of 3*3 matrix will be stored in antwort variable
            result(a+1,b+1)=antwort;
     end
   end
   i=i+1;
end

%%
%%Edge_detection
%This while loop will run e(user input) number of times to run the Edge detection filter
%Convolution operation for edge detection  
while j<e
    IM_edgedet=result;
    for a=1:m-2
       for b=1:n-2
            acc=IM_edgedet(a:a+2,b:b+2);
            res=acc.*Ed;
            antwort=sum(sum(res));
            result(a+1,b+1)=antwort;
        end
    end
    j=j+1;
end
%%
%%Sharpen
%This while loop will run s(user input) number of times to run the sharpen filter 
%Convolution operation for sharpen 
while (k<s)
        IM_sharpen=result;
       for a=1:m-2
          for b=1:n-2
            acc=IM_sharpen(a:a+2,b:b+2);
            res=acc.*Sh;
            antwort=sum(sum(res));
            result(a+1,b+1)=antwort;
          end
       end
       k=k+1;
 end

recall = uint8(result);
recall=recall(2:m-1,2:n-1);
imagecall(AM,recall);   %Function call
%% Show result
function imagecall(IM,immag)
% Create a figure objet w/o tool and menu bars. It is a now a "window".
     fig = figure(1);
     fig.ToolBar="none";
     fig.MenuBar="none";

% Two plots in one window
     subplot(1,2,1)
     image(IM);
     title('Original');
     axis('image'); 
     axis('off');
     colormap(gray); 

     subplot(1,2,2)
     image(immag);
     title('Filtered Image');
     axis('image'); 
     axis('off');
     colormap(gray);
     ss=input('Are you want to save the file : yes or no \n','s');
     if ss == "yes"
         gg=input('Please type the name of the file : \n','s');%Type the file name with the file format(.pgm)
         imwrite(immag,gg,"pgm");
         fprintf('\n');
         fprintf("The file has been saved under the given name\n");
     else
         fprintf("The displayed image has not been saved.Thank you\n");
     end

end



