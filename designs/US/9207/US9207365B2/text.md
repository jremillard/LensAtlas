# Imaging lens and solid state imaging device

Text of US9207365B2 as published by the US patent office. It is included for reference and is not covered by
the MIT license of this repository. The office's text can have reading errors in its numbers. The PDF
is the original: see [source.md](source.md).

## Abstract

According to one embodiment, an imaging lens includes a first optical system and a microlens array. The first optical system includes an optical axis. The microlens array is provided between the first optical system and an imaging element. The microlens array includes microlens units provided in a first plane. The imaging element includes pixel groups. Each of the pixel groups includes pixels. The microlens units respectively overlap the pixel groups when projected onto the first plane. The first optical system includes an aperture stop, a first lens, a second lens, a third lens, and a fourth lens. The first lens is provided between the aperture stop and the microlens array. The second lens is provided between the first lens and the microlens array. The third lens is provided between the second lens and the microlens array. The fourth lens is provided between the third lens and the microlens array.

## Background and drawings

CROSS-REFERENCE TO RELATED APPLICATIONS
(1) This application is based upon and claims the benefit of priority from Japanese Patent Application No. 2013-193519, filed on Sep. 18, 2013; the entire contents of which are incorporated herein by reference.
FIELD
(2) Embodiments described herein relate generally to an imaging lens and a solid state imaging device.
BACKGROUND
(3) Various methods are being used as imaging technology that can obtain lengths in the depth direction of a subject as two-dimensional information (a range image) such as technology that uses a reference beam to measure the reflected light intensity and/or return time from the subject, stereoscopic ranging technology using multiple cameras, etc. Better subject recognition is possible by using range image information than by using the image information obtained from a normal camera. Therefore, the demand is increasing for applications of range image information as new input information in relatively inexpensive products for appliances, games, industrial applications, etc.
(4) Among distance imaging methods, a solid state imaging device that includes an imaging optical system and multiple optical systems has been proposed as a configuration in which a single camera is used to obtain many sets of parallax and the ranging is performed based on triangulation. In such a solid state imaging device, multiple optical systems are disposed as a re-imaging optical system between the imaging optical system and the imaging element. For example, a microlens array in which many microlenses are formed on a plane is used as the multiple optical systems.
(5) Multiple pixels are disposed under each of the microlenses. The images that are demagnified by the imaging optical systems are imaged on the imaging element by the microlens array. The simple-eye images that are imaged have viewpoints shifted by the amount of parallax existing due to the arrangement position of each microlens.
(6) The distance estimation of the subject is possible using the principle of triangulation by performing signal processing of the images of the parallax image groups obtained from many microlenses. Further, it is possible to reconstruct the images as a two-dimensional image by performing image processing to link the images together.
(7) In an imaging lens and a solid state imaging device, it is desirable to acquire both a high-precision range image and a good visible image.

## Description

BRIEF DESCRIPTION OF THE DRAWINGS
(1) FIG. 1 is a block diagram illustrating a solid state imaging device according to the embodiment;
(2) FIG. 2 is a schematic cross-sectional view illustrating the solid state imaging device according to the embodiment;
(3) FIG. 3A and FIG. 3B illustrate the relationship between light ray groups and the distance from the subject to the imaging lens;
(4) FIG. 4 illustrates the geometrical optical relationship of the microlenses at the optical-axis center of the imaging lens;
(5) FIG. 5A to FIG. 5C illustrate the overlapping field of view relationship of the microlenses;
(6) FIG. 6A to FIG. 6E illustrate the method for reconstructing the two-dimensional image;
(7) FIG. 7 illustrates the arithmetic average;
(8) FIG. 8 shows the heights of light rays passing through the lens cross sections;
(9) FIG. 9 shows the flattening of the exit pupil;
(10) FIG. 10 illustrates the configuration of the imaging lens according to the embodiment;
(11) FIG. 11 is a schematic plan view illustrating the arrangement of the microlens units;
(12) FIG. 12 is a ray diagram of the microlenses;
(13) FIG. 13 is a ray diagram of the microlenses;
(14) FIG. 14 is a ray diagram of the microlens;
(15) FIG. 15 shows aberration curves of the microlens;
(16) FIG. 16 is a ray diagram of the microlens;
(17) FIG. 17 shows aberration curves of the microlens;
(18) FIG. 18 is a ray diagram of the microlens;
(19) FIG. 19 shows aberration curves of the microlens;
(20) FIG. 20 illustrates the configuration of an imaging lens according to a first example;
(21) FIG. 21 is various aberration diagrams of the imaging lens according to the first example;
(22) FIG. 22 is various aberration diagrams of the imaging lens according to the first example;
(23) FIG. 23 illustrates the exit pupil position of the imaging lens according to the first example;
(24) FIG. 24 illustrates the configurations and numerical values of the exit pupils of the imaging lens according to the first example;
(25) FIG. 25 illustrates the configuration of an imaging lens according to a second example;
(26) FIG. 26 is various aberration diagrams of the imaging lens according to the second example;
(27) FIG. 27 is various aberration diagrams of the imaging lens according to the second example;
(28) FIG. 28 illustrates the exit pupil position of the imaging lens according to the second example;
(29) FIG. 29 illustrates the configurations and numerical values of the exit pupils of the imaging lens according to the second example;
(30) FIG. 30 illustrates the configuration of an imaging lens according to a third example;
(31) FIG. 31 is various aberration diagrams of the imaging lens according to the third example;
(32) FIG. 32 is various aberration diagrams of the imaging lens according to the third example;
(33) FIG. 33 illustrates the exit pupil position of the imaging lens according to the third example;
(34) FIG. 34 illustrates the configurations and numerical values of the exit pupils of the imaging lens according to the third example;
(35) FIG. 35 illustrates the configuration of an imaging lens according to a fourth example;
(36) FIG. 36 is various aberration diagrams of the imaging lens according to the fourth example;
(37) FIG. 37 is various aberration diagrams of the imaging lens according to the fourth example;
(38) FIG. 38 illustrates the exit pupil position of the imaging lens according to the fourth example;
(39) FIG. 39 illustrates the configurations and numerical values of the exit pupils of the imaging lens according to the fourth example;
(40) FIG. 40 illustrates the configuration of an imaging lens according to a fifth example;
(41) FIG. 41 is various aberration diagrams of the imaging lens according to the fifth example;
(42) FIG. 42 is various aberration diagrams of the imaging lens according to the fifth example;
(43) FIG. 43 illustrates the exit pupil position of the imaging lens according to the fifth example;
(44) FIG. 44 illustrates the configurations and numerical values of the exit pupils of the imaging lens according to the fifth example;
(45) FIG. 45 illustrates the configuration of an imaging lens according to a sixth example;
(46) FIG. 46 is various aberration diagrams of the imaging lens according to the sixth example;
(47) FIG. 47 is various aberration diagrams of the imaging lens according to the sixth example;
(48) FIG. 48 illustrates the exit pupil position of the imaging lens according to the sixth example;
(49) FIG. 49 illustrates the configurations and numerical values of the exit pupils of the imaging lens according to the sixth example;
(50) FIG. 50 illustrates the configuration of an imaging lens according to a seventh example;
(51) FIG. 51 is various aberration diagrams of the imaging lens according to the seventh example;
(52) FIG. 52 is various aberration diagrams of the imaging lens according to the seventh example;
(53) FIG. 53 illustrates the exit pupil position of the imaging lens according to the seventh example;
(54) FIG. 54 illustrates the configurations and numerical values of the exit pupils of the imaging lens according to the seventh example;
(55) FIG. 55 illustrates the configuration of an imaging lens according to an eighth example;
(56) FIG. 56 is various aberration diagrams of the imaging lens according to the eighth example;
(57) FIG. 57 is various aberration diagrams of the imaging lens according to the eighth example;
(58) FIG. 58 illustrates the exit pupil position of the imaging lens according to the eighth example;
(59) FIG. 59 illustrates the configurations and numerical values of the exit pupils of the imaging lens according to the eighth example;
(60) FIG. 60 illustrates the configuration of an imaging lens according to a ninth example;
(61) FIG. 61 is various aberration diagrams of the imaging lens according to the ninth example;
(62) FIG. 62 is various aberration diagrams of the imaging lens according to the ninth example;
(63) FIG. 63 illustrates the exit pupil position of the imaging lens according to the ninth example; and
(64) FIG. 64 illustrates the configurations and numerical values of the exit pupils of the imaging lens according to the ninth example.
DETAILED DESCRIPTION
(65) According to one embodiment, an imaging lens includes a first optical system and a microlens array. The first optical system includes an optical axis. The microlens array is provided between the first optical system and an imaging element. The microlens array includes a plurality of microlens units provided in a first plane. The imaging element includes a plurality of pixel groups. Each of the pixel groups includes a plurality of pixels. The microlens units respectively overlap the pixel groups when projected onto the first plane. The first optical system includes an aperture stop, a first lens, a second lens, a third lens, and a fourth lens. The first lens is provided between the aperture stop and the microlens array, and has a positive refractive power. The first lens has a first surface, and a second surface, the first surface opposing the aperture stop, the second surface being provided between the first surface and the microlens array. The second lens is provided between the first lens and the microlens array, and has a negative refractive power. The second lens has a third surface, and a fourth surface, the third surface opposing the second surface, the fourth surface being provided between the third surface and the microlens array. The third lens provided is between the second lens and the microlens array, and has a positive refractive power. The third lens has a fifth surface, and a sixth surface, the fifth surface opposing the fourth surface, the sixth surface being provided between the fifth surface and the microlens array. The fourth lens is provided between the third lens and the microlens array, and has a negative refractive power. The fourth lens has a seventh surface, and an eighth surface, the seventh surface opposing the sixth surface, the eighth surface being provided between the seventh surface and the microlens array. A curvature radius of the first surface is positive. A curvature radius of the third surface and a curvature radius of the fourth surface are positive. A curvature radius of the fifth surface and a curvature radius of the sixth surface are negative. A curvature radius of the seventh surface and a curvature radius of the eighth surface are positive. At least one selected from the first to eighth surfaces has an aspherical configuration. Formulas (1) to (5) are satisfied, where f is a focal length of the first optical system, f1 is a focal length of the first lens, f2 is a focal length of the second lens, f3 is a focal length of the third lens, TL is a distance between the aperture stop and the imaging element, R7 is a curvature radius of the seventh surface, R8 is a curvature radius of the eighth surface, and D34 is an air spacing distance along the optical axis between the third lens and the fourth lens:
0.85≦|f1/f<1.0  (1)
1.5<|f2|/f<3.0  (2)
TL/f<1.3  (3)
1<(R7+R8)/(R7−R8)<5  (4)
0<D34/f<0.05  (5).
(66) Various embodiments will be described hereinafter with reference to the accompanying drawings. In the description hereinbelow, similar members are marked with like reference numerals, and a description is omitted as appropriate for members once described.
(67) Configuration of Camera Module
(68) FIG. 1 is a block diagram illustrating a solid state imaging device according to the embodiment.
(69) The solid state imaging device 1 shown in FIG. 1 is, for example, a camera module.
(70) As shown in FIG. 1, the solid state imaging device 1 includes an imaging module unit 10 and an imaging signal processor (hereinbelow, also called an ISP (Image Signal Processor)) 20.
(71) The imaging module unit 10 includes an imaging optical system (a first optical system) 12, a microlens array 14 (hereinbelow, also called the MLA (Micro Lens Array)), an imaging element (a solid-state imaging element 16), and an imaging circuit 18.
(72) The imaging optical system 12 functions as an imaging optical system that guides the light from the subject onto the solid-state imaging element 16. The solid-state imaging element 16 functions as an element that converts the light guided by the imaging optical system 12 into a signal charge. Multiple pixels (e.g., photodiodes used as photoelectric conversion elements) are arranged in a two-dimensional array configuration along the light reception surface.
(73) The microlens array 14 includes, for example, multiple microlens units 14a. The microlens units 14a may be micro-optical systems such as prisms, etc. The individual microlens units 14a of the microlens array 14 demagnify the light ray group that is imaged at the imaging plane (the virtual imaging plane) by the imaging optical system 12. The image that is demagnified by each of the microlens units 14a is imaged on a pixel block (a group of multiple pixels) corresponding to the microlens unit 14a.
(74) The imaging circuit 18 includes a drive circuit unit (not shown) that drives the pixels of the pixel array of the solid-state imaging element 16, and a pixel signal processing circuit unit (not shown) that processes the signals output from the pixel region.
(75) The drive circuit unit includes, for example, a vertical selection circuit that sequentially selects the pixels to be driven in the vertical direction by horizontal line (row) units, a horizontal selection circuit that sequentially selects the pixels to be driven by column units, and a TG (timing generator) circuit that drives the vertical selection circuit and the horizontal selection circuit by various pulses.
(76) The pixel signal processing circuit unit includes an AD conversion circuit that performs digital conversion of the analog electrical signals from the pixel region, a gain control/amplifier circuit that performs gain control and/or amplifier operations, and a digital signal processing circuit that performs correction processing of the digital signals, etc.
(77) The ISP 20 includes a camera module I/F (an interface) 22, an image acquisition unit 24, a signal processing unit 26, and a driver I/F 28. The image acquisition unit 24 acquires, from the camera module I/F 22, the raw image obtained by the imaging by the imaging module unit 10.
(78) The signal processing unit 26 implements signal processing of the raw image acquired by the image acquisition unit 24. The driver I/F (the interface) 28 outputs the image signal that has undergone the signal processing of the signal processing unit 26 to a not-shown display driver. The display driver displays the image that is imaged by the solid state imaging device 1.
(79) Member Configuration of Camera Module
(80) FIG. 2 is a schematic cross-sectional view illustrating the solid state imaging device according to the embodiment.
(81) In the solid state imaging device 1 according to the embodiment as shown in FIG. 2, the solid-state imaging element 16 is formed in a semiconductor substrate 16a. The solid-state imaging element 16 includes multiple pixel groups 16e. Each of the multiple pixel groups 16e includes multiple pixels 16b. The multiple pixels 16b include photodiodes and are provided on the semiconductor substrate 16a. The pitch (the pixel pitch) between the mutually-adjacent pixels 16b is, for example, not less than about 0.7 micrometers (μm) and not more than about 2.7 μm. The size of the solid-state imaging element 16 is, for example, not less than about 3.0 millimeters (mm) and not more than about 6.0 mm in the longitudinal direction and not less than about 4.0 mm and not more than about 8.0 mm in the lateral direction. The volume of the entire solid state imaging device 1 is, for example, about 1 cubic centimeter (cm.sup.3).
(82) A drive/read-out circuit (not shown) that drives the pixels 16b and reads the signals from the pixels 16b is formed on the semiconductor substrate 16a.
(83) On each of the multiple pixels 16b, a color filter 16c of R (having a high transmittance for light of the red wavelength light region), G (having a high transmittance for light of the green wavelength light region), B (having a high transmittance for light of the blue wavelength light region), or W (transmitting red, green, and blue wavelength light) is formed for every pixel 16b. A pixel concentrating microlens 16d may be formed at the upper portion of the color filter 16c every one pixel 16b.
(84) The microlens array 14 is disposed on the color filter 16c. The microlens array 14 includes a visible light-transmissive substrate 14b, and the microlens units 14a formed on the visible light-transmissive substrate 14b. The microlens units 14a are disposed on the solid-state imaging element 16 side as viewed from the visible light-transmissive substrate 14b. The multiple microlens units 14a are provided in a first plane 14p. The multiple microlens units 14a are arranged in a two-dimensional array configuration on the visible light-transmissive substrate 14b. The microlens units 14a are provided to correspond to the pixel blocks made of the multiple pixels 16b provided on the semiconductor substrate 16a. In other words, the multiple microlens units 14a respectively overlap the multiple pixel groups 16e when projected onto the first plane 14p. Each of the microlens units 14a functions as an optical system that performs demagnification and imaging onto the corresponding pixel block.
(85) The visible light-transmissive substrate 14b is provided to be separated from the solid-state imaging element 16. A spacer 42 that includes a resin material, etc., is provided between the visible light-transmissive substrate 14b and the semiconductor substrate 16a in which the solid-state imaging element 16 is formed. The visible light-transmissive substrate 14b is bonded to the semiconductor substrate 16a via the spacer 42. The alignment when bonding the semiconductor substrate 16a and the visible light-transmissive substrate 14b is performed using an alignment mark, etc., as a reference.
(86) The visible light-transmissive substrate 14b may be a material that not only transmits visible light but also cuts, for example, unnecessary near-infrared light. A multilayered film or a single-layer film that transmits visible light and reflects near-infrared light may be formed in the visible light-transmissive substrate 14b.
(87) Also, an optical filter 43 is provided at the upper portion of the visible light-transmissive substrate 14b as necessary. In the example, the optical filter 43 is provided between the imaging optical system 12 and the microlens array 14. In the case where the visible light-transmissive substrate 14b does not function to cut near-infrared light, the optical filter 43 that has a similar function is disposed separately.
(88) Further, an electrode pad 44 for reading the pixels 16b is provided in the semiconductor substrate 16a. A vertical electrical connection 46 that is electrically connected to a processing and driver chip is made in the lower portion of the electrode pad 44 to pierce the semiconductor substrate 16a.
(89) The semiconductor substrate 16a is electrically connected to the processing and driver chip 50 via the vertical electrical connection 46 and a bump 48. The drive processing circuit (the imaging circuit 18) that drives the solid-state imaging element 16 and processes the signals that are read is formed in the processing and driver chip 50. The electrical connection between the semiconductor substrate 16a and the processing and driver chip 50 is not limited to the vertical electrical connection 46; and the electrical connection may be made by a metal wire, etc., between electrode pads provided on the two chips.
(90) The imaging optical system 12 is provided above the visible light-transmissive substrate 14b. The imaging optical system 12 includes multiple lenses. The imaging optical system 12 is mounted to a lens optical column 62. The lens optical column 62 is mounted to a lens holder 64. Due to the relationship between the insertion pressure and the output image, the mounting position of the imaging optical system 12 may be adjusted when mounting the lens holder 64.
(91) A light-shielding cover 52 that shields unnecessary light is mounted around the semiconductor substrate 16a, the visible light-transmissive substrate 14b, and the processing and driver chip 50. A module electrode 54 that electrically connects the processing and driver chip 50 to the outside is provided in the lower portion of the processing and driver chip 50.
(92) Microlens Geometrical Optical Relationship Diagram
(93) The geometrical optical relationship of the optical system (the virtual image optical system) of the solid state imaging device 1 of the embodiment will now be described.
(94) FIG. 3A and FIG. 3B illustrate the relationship between light ray groups and the distance from the subject to the imaging lens.
(95) FIG. 4 illustrates the geometrical optical relationship of the microlenses at the optical-axis center of the imaging lens.
(96) FIG. 5A to FIG. 5C illustrate the overlapping field of view relationship of the microlenses.
(97) The imaging optical system 12 has an optical axis Ox. In the description hereinbelow, only the area proximal to the optical axis of the lenses of the imaging optical system 12 is described for simplification.
(98) When considering only the imaging optical system 12, a chief ray from a subject point P on the optical axis and peripheral light which is from the same family of light rays as the chief ray are imaged at a virtual imaging plane 70 which is determined by the focal length f of the imaging optical system and a distance A between the imaging optical system 12 and the subject point 100P so that the relationship of Formula 1 is satisfied.
(99)                               1          f                =                              1            A                    +                      1            B                                              [                  Formula          ⁢                                          ⁢          1                ]
(100) Here, f is the focal length of the imaging optical system 12, A is the distance from an object-side principal plane 12a of the imaging optical system 12 to the subject point 100P, and B is the distance from an image-side principal plane 12a of the imaging optical system 12 to a virtual imaging point P′70. The image magnification (the horizontal magnification) of the imaging optical system 12 is expressed by Formula 2 recited below.
(101)                     M        =                  B          A                                    [                  Formula          ⁢                                          ⁢          2                ]
(102) Here, in the embodiment, the virtual imaging point P′70 of the imaging optical system 12 is positioned rearward (on the side opposite to the subject 100) of the solid-state imaging element 16. In other words, the solid-state imaging element 16 is provided between the virtual imaging point P′70 and the imaging optical system 12. For example, the virtual imaging point P′70 is a point that is positioned at the focal length f from the imaging optical system 12. In such a case, because the microlens units 14a are disposed frontward of the virtual imaging point P′70, the light is concentrated onto the surface of the solid-state imaging element 16 that includes the pixels and is positioned frontward of the virtual imaging plane 70. In such a case, light ray groups 80 and 82 are demagnified and imaged with a virtual image relationship. The optical imaging system of the microlens units 14a is expressed by Formula 3 recited below.
(103)                               1          g                =                              -                          1              C                                +                      1            D                                              [                  Formula          ⁢                                          ⁢          3                ]
(104) Here, g is the focal length of the microlens units 14a, C is the distance from the object-side principal plane of the microlens units 14a to the virtual imaging point P′70, and D is the distance from the image-side principal plane of the microlens units 14a to the optical imaging points of the microlenses. In such a case, the image magnification due to the optical imaging system of the microlens units 14a is expressed by Formula 4 recited below.
(105)                     N        =                  D          C                                    [                  Formula          ⁢                                          ⁢          4                ]
(106) Here, variable E of Formula 5 recited below is introduced from the geometrical optical relationship. Variable E is a fixed design value in the case where the optical system is a fixed focus optical system.
E=B−C  [Formula 5]
(107) Here, for two adjacent microlens units 14a, L.sub.ML is the arrangement pitch of the microlens units 14a or the distance between the microlens units 14a. In such a case, light ray groups 84a, 84b, 84c, and 86 that are emitted from the same subject are distributed by adjacent multiple microlens units 14a to be imaged on the multiple locations of image points p1, p2, p3, . . . . Here, L.sub.ML and an image shift length Δ on one side are expressed by Formula 6 recited below from the geometrical optical relationship of the chief rays 84a, 84b, and 84c for each of the microlens units 14a shown in FIG. 4.
(108)                               C                      L            ML                          =                  D          Δ                                    [                  Formula          ⁢                                          ⁢          6                ]
(109) From Formula 1, Formula 2, and Formula 6, the shift length Δ of the image and the distance A from the imaging optical system 12 to the subject have the relationship shown in Formula 7 recited below.
(110)                     A        =                                            (                                                1                  f                                -                                  1                  B                                            )                                      -              1                                =                                                    (                                                      1                    f                                    -                                      1                                          E                      +                      C                                                                      )                                            -                1                                      =                                          (                                                      1                    f                                    -                                      1                                          E                      +                                                                        DL                          ML                                                Δ                                                                                            )                                            -                1                                                                        [                  Formula          ⁢                                          ⁢          7                ]
(111) In Formula 7, f, E, and L.sub.ML are parameters of design and are known fixed values; and Δ and D are determined uniquely from A.
(112) Here, D can be taken to be a fixed value D0 because the change amount of D is extremely small compared to the change amount of A. D0 is the distance from the image-side principal plane of the microlens units 14a to the surface of the solid-state imaging element 16. In such a case, Formula 7 is expressed as Formula 8 recited below.
(113)                     A        =                                            (                                                1                  f                                -                                  1                  B                                            )                                      -              1                                =                                                    (                                                      1                    f                                    -                                      1                                          E                      +                      C                                                                      )                                            -                1                                      =                                          (                                                      1                    f                                    -                                      1                                          E                      +                                                                                                    D                            0                                                    ⁢                                                      L                            ML                                                                          Δ                                                                                            )                                            -                1                                                                        [                  Formula          ⁢                                          ⁢          8                ]
(114) Here, because f, E, D0, and L.sub.ML are design values and are known, the subject distance A is calculatable if the shift length Δ of the image can be sensed from the imaging element surface.
(115) Image matching between the images of adjacent microlenses recorded by the imaging element is used to determine the shift length Δ between the images when using the imaging lens and the microlenses to image the light rays emitted from one subject point P at p1, p2, p3, . . . .
(116) For the image matching, a well-known template matching method that examines, for example, the degree of similarity and/or the degree of dissimilarity between two images can be used. Further, when determining the shift position more precisely, the shift length can be determined more precisely by interpolating the degree of similarity and/or the degree of dissimilarity obtained for each pixel unit using a continuous fitting function, etc., and determining the subpixel positions where the fitting function has a maximum and/or a minimum.
(117) Method for Reconstructing Two-Dimensional Image
(118) A method for reconstructing a two-dimensional image without overlap from the microlens image groups when the same subject is multiply imaged will now be described with reference to FIG. 5A to FIG. 5C.
(119) The case is considered where there are three adjacent microlens units 14a; and the three adjacent microlens units 14a respectively form microlens images 91a, 91b, and 91c at the surface of the solid-state imaging element 16 as shown in FIG. 5B.
(120) Thus, to form the microlens images without overlap, it is sufficient for the F-number of the imaging optical system 12 and the F-number of the microlenses to match.
(121) A field of view 93a, a field of view 93b, and a field of view 93c at the virtual imaging plane 70 are the fields of view where the images 91a, 91b, and 91c of the microlenses are imaged and are areas that overlap as shown in FIG. 5C. 5B and FIG. 5C show the case where an image demagnification ratio N is 0.5; and each field of view is multiplied by 0.5 to be imaged with a relationship such that each subject point overlaps two or more times. For the relationship N=0.5, the image at the virtual imaging plane 70 can be reproduced by multiplying each microlens image by 1/N, i.e., by 2.
(122) The image demagnification ratio N can be known from the microlens image group after the imaging because Formula 9 recited below can be derived from the relationship of Formula 4 and Formula 6.
(123)                     N        =                              D            C                    =                      Δ                          L              ML                                                          [                  Formula          ⁢                                          ⁢          9                ]
(124) Because the pitch L.sub.ML of the microlenses is known, the image demagnification ratio N can be determined by determining the shift length Δ of the same subject from the images. The pitch L.sub.ML is, for example, not less than about 10 μm and not more than about 60 μm.
(125) Synthesizing Method for Reconstructing Two-Dimensional Image
(126) The image synthesizing method for reconstructing the two-dimensional image will now be described.
(127) FIG. 6A to FIG. 6E illustrate the method for reconstructing the two-dimensional image.
(128) FIG. 6A shows a flowchart of the image synthesizing method. FIG. 6B shows an example of a plenoptic image; FIG. 6C shows an enlargement and arithmetic average example of the pixel signals; FIG. 6D shows an example of the coordinate correspondence of the signals of the pixels; and FIG. 6E shows an example of the two-dimensional image.
(129) First, as shown in FIG. 6A, the output of the plenoptic image (referring to FIG. 6B) from the imaging element is obtained (step S101). The plenoptic image is, for example, a raw image. The plenoptic image includes multiple picture cells (pixels); and each of the multiple pixels corresponds to one selected from mutually-different multiple colors (e.g., red, green, and blue). Then, white balance processing of the plenoptic raw image output from the imaging element is performed to adjust the signal balance of B (blue), G (green), and R (red) (step S102). In other words, the white balance processing adjusts the signal balance between the multiple colors.
(130) Continuing, for example, because there is no G and B signal information at the position of the R pixels, demosaicing is performed to make the G and B signals by estimating the G and B signals by referring to the pixels disposed around the R pixels (step S103). In other words, for example, the multiple pixels include a first pixel (a first picture cell) corresponding to a first color (e.g., red). The demosaicing estimates the signal of a second color (e.g., green or blue) of the first pixel by referring to the pixels of the multiple pixels disposed around the first pixel. Although it is sufficient to simply perform processing to find the average from the surrounding pixels, various methods are possible as necessary such as widening the pixel area that is referred to, etc. (referring to FIG. 6C). The demosaicing is performed similarly for the G pixels and the B pixels.
(131) Continuing, the image points p1, p2, . . . , pn that correspond to one subject point P (a first point) such as that shown in FIG. 6D have an n-to-1 correspondence with a signal S′.sub.p after the synthesis of the pixel signal values S.sub.p1, S.sub.p2, . . . , S.sub.pn recorded by the imaging element (step S104). That is, the plenoptic image includes the multiple image points p1, p2, . . . , pn corresponding to the subject point P of the subject. The correspondence between the first point and each of the multiple image points p1, p2, . . . , pn is calculated in step S104. The correspondence method is performed by sensing the relationship of the image point shift length 4 or the overlap relationship of the fields of view from the image as described above. Subsequently, two-dimensional image synthesis is performed (step S105); the two-dimensional image (referring to FIG. 6E) is obtained; and the flow ends. For example, the pixel values of the multiple image points p1, p2, . . . , pn are synthesized based on the correspondence calculated in step S104. Thereby, a post-synthesis signal corresponding to the subject point P is calculated. Thus, the two-dimensional image is calculated.
(132) The two-dimensional image synthesis will now be described.
(133) FIG. 7 illustrates the arithmetic average.
(134) Here, the pixel signal values S.sub.p1, S.sub.p2, . . . , S.sub.pn and noise values N.sub.p1, N.sub.p2, . . . , N.sub.pn of the pixels are used in the description. First, luminance correction processing of each pixel signal value and noise value is performed. Then, luminance correction coefficients a.sub.1, a.sub.2, . . . , a.sub.n are multiplied respectively by the pixel signal values S.sub.p1, S.sub.p2, . . . , S.sub.pn.
(135) Continuing, the post-synthesis signal value S′.sub.p is calculated by the arithmetic average of the values after the multiplications as shown in Formula 10 recited below. Also, a noise value N′.sub.p included in the post-synthesis signal value at this time is as shown in Formula 11.
S′.sub.p=(a.sub.1.Math.S.sub.p1+a.sub.2.Math.S.sub.p2+ . . . +a.sub.n.Math.S.sub.pn)/n  [Formula 10]
N′.sub.p=(a.sub.1.sup.2.Math.n.sub.p1.sup.2+a.sub.2.sup.2.Math.n.sub.p2.sup.2+ . . . +a.sub.n.sup.2.Math.n.sub.pn.sup.2).sup.0.5/n[Formula 11]
Relationship Between Ranging Performance and Configuration of Exit Pupil
(136) FIG. 8 shows the heights of light rays passing through the lens cross sections.
(137) FIG. 9 shows the flattening of the exit pupil.
(138) As shown in FIG. 8, the imaging optical system 12 includes an aperture stop 5, a first lens L1, a second lens L2, a third lens L3, and a fourth lens L4. The first lens L1 is provided between the aperture stop S and the microlens array 14. The second lens L2 is provided between the first lens L1 and the microlens array 14. The third lens L3 is provided between the second lens L2 and the microlens array 14. The fourth lens L4 is provided between the third lens L3 and the microlens array 14.
(139) The lens group that includes the first lens L1, the second lens L2, the third lens L3, and the fourth lens L4 is the main lens. As shown in FIG. 8, in the case where a virtual plane is disposed in the space between the second lens L2 and the third lens L3 through which off-axis light rays passes, the following definitions are made for the light rays that pass through the virtual plane.
(140) For example, off-axis light rays that travel in a direction intersecting the optical axis Ox are considered. Off-axis light rays L23 include an upper light ray L23u, a lower light ray L23d, and a chief ray L23m. The lower light ray L23d is positioned between the upper light ray L23u and the optical axis Ox at the virtual plane. The chief ray L23m is positioned between the upper light ray L23u and the lower light ray L23d at the virtual plane.
(141) h(G23iCR) is the height at which the chief ray L23m of the off-axis light rays passes through the virtual plane.
(142) h(G23iUR) is the height at which the upper light ray L23u of the off-axis light rays passes through the virtual plane.
(143) h(G23iDW) is the height at which the lower light ray L23d of the off-axis light rays passes through the virtual plane.
(144) The following definitions are made for the chief ray of the off-axis light rays propagating through the page surface.
(145) hx(G23iURX) is the length in the depth direction where the light ray in the perpendicular plane (passing through the sagittal plane) passes through the virtual plane.
(146) The configuration of an exit pupil EP shown in FIG. 9 is the configuration at the virtual plane of the off-axis light rays. The configuration of the exit pupil EP is, for example, treated as an ellipse. In such a case, the configuration of the exit pupil EP has a first diameter and a second diameter. The first diameter is the diameter along a first direction (the X-direction) in the virtual plane of the exit pupil EP. The second diameter is the diameter along a second direction (the Y-direction) in the virtual plane of the exit pupil EP. The following definitions are made for the flattening of the exit pupil EP.
(147) ½ times the first diameter is a. In the case where the exit pupil EP is treated as substantially a circle or an ellipse, the first diameter is the major diameter of the length of the pupil at the exit pupil position; and a=hx(G23iURX).
(148) ½ times the second diameter is b. In the case where the exit pupil EP is treated as substantially a circle or an ellipse, the second diameter is the minor diameter of the length of the pupil at the exit pupil position; and b=(hy(G23iUR)−hy(G23iDW))/2.
(149) Flattening ρ is defined as ρ=|1−b/a| for the radius a and the radius b.
(150) The uniformity of the light ray group passing through the exit pupil EP is important for the relationship between the flattening and the ranging performance. As shown in FIG. 8, for higher ranging precision, it is important to design so that the proportion of b′/b″ to b/b approaches 1, where the position proportion of the light rays group passing through the aperture stop (the aperture stop S) is b/b.
(151) At the optical axis vicinity, the change of the proportion of b′/b″ to b/b is small; and problems due to distortion do not occur easily. On the other hand, at positions having high angles of view, the change of the proportion of b′/b″ to b/b is large; and ranging errors due to the distortion occur easily. Therefore, it is necessary for the circular cross section of the light ray group not to flatten or to have a uniform interior as much as possible from the optical axis vicinity to positions having high angles of view.
(152) Formulas and Parameters of Lens Configuration
(153) In the following description, the optical axis direction of the lens is taken as the Z-direction; one direction normal to the optical axis is taken as the Y-direction; and a direction orthogonal to the Z-direction and the Y-direction is taken as the X-direction. The positive direction of the Z-direction is the direction from the object side of the main lens group toward the image plane.
(154) Counting from the object side, the curvature radius of the ith surface (including the aperture stop surface) is Ri; the surface spacing along the optical axis between the ith and (i+1)th surfaces is Di; and counting from the object side, the refractive index and Abbe number of the jth lens are nj and vj, respectively.
(155)                     z        =                                            cY              2                                      1              +                                                1                  -                                                            (                                              1                        +                        K                                            )                                        ⁢                                          c                      2                                        ⁢                                          Y                      2                                                                                                    +                                    a              4                        ⁢                          Y              4                                +                                    a              6                        ⁢                          Y              6                                +          .Math.          +                                    a              20                        ⁢                          Y              20                                                          [                  Formula          ⁢                                          ⁢          12                ]
(156) In Formula 12, c is the curvature of the aspherical surface vertex, K is the conic constant, aI is the aspheric constant, Y is the height from the optical axis, and Z is the distance from the tangent plane to the points on the aspherical surface at the lens surface vertex.
(157) Lens Configuration
(158) A specific lens configuration will now be described.
(159) FIG. 10 illustrates the configuration of the imaging lens according to the embodiment.
(160) As shown in FIG. 10, the imaging lens 110 includes the microlens array MLA (14) and the imaging optical system 12 which is the first optical system. In FIG. 10, S is the aperture stop, R1 is a surface (a first surface) on the object side of the first lens L1, R2 is a surface (a second surface) on the image side of the first lens L1, R3 is a surface (a third surface) on the object side of the second lens L2, R4 is a surface (a fourth surface) on the image side of the second lens L2, R5 is a surface (a fifth surface) on the object side of the third lens L3, R6 is a surface (a sixth surface) on the image side of the third lens L3, R7 is a surface (a seventh surface) on the object side of the fourth lens L4, R8 is a surface (an eighth surface) on the image side of the fourth lens L4, R9 is a surface (a ninth surface) on the object side of the microlens array MLA, R1.0 is a surface (a tenth surface) on the image side of the microlens array MLA, and DT is the imaging plane of the solid-state imaging element 16. The imaging plane is the plane in which the multiple pixels are provided.
(161) The first surface R1 opposes the aperture stop S. The second surface R2 is provided between the first surface R1 and the microlens array MLA (14).
(162) The third surface R3 opposes the second surface R2. The fourth surface R4 is provided between the third surface R3 and the microlens array MLA (14).
(163) The fifth surface R5 opposes the fourth surface R4. The sixth surface R6 is provided between the fifth surface R5 and the microlens array MLA (14).
(164) The seventh surface R7 opposes the sixth surface R6. The eighth surface R8 is provided between the seventh surface R7 and the microlens array MLA (14).
(165) The imaging lens 110 according to the embodiment can acquire both a high-precision range image and a good visible image.
(166) The imaging optical system 12 includes the aperture stop S, the first lens L1 having a positive refractive power, the second lens L2 having a negative refractive power, the third lens L3 having a positive refractive power, and the fourth lens L4 having a negative refractive power that are disposed in this order from the object side toward the image plane side. The lens group that includes the first lens L1, the second lens L2, the third lens L3, and the fourth lens L4 is the main lens.
(167) The microlens array MLA (14) and the solid-state imaging element 16 are disposed on the image side of the imaging optical system 12.
(168) The microlens array MLA (14) is disposed between the imaging optical system 12 and the solid-state imaging element 16 including the multiple pixels. The microlens array MLA (14) is provided between the imaging optical system 12 and the focal position of the imaging optical system 12. In other words, the microlens array MLA (14) is disposed on the object side of the focal position of the imaging optical system 12. The microlens array MLA (14) includes the multiple microlens units 14a. One microlens unit 14a overlaps at least two pixels as viewed from the optical axis direction. Each of the multiple microlens units 14a overlaps at least two pixels of the multiple pixels 16b when projected onto the first plane 14p.
(169) In the embodiment, the main lens may include a lens that substantially does not have power. Also, the entire lens configuration may include a lens (e.g., the cover glass CG) that substantially does not have power.
(170) Here, the orientations of the first lens L1, the second lens L2, the third lens L3, and the fourth lens L4 are as follows.
(171) The configuration of the first lens L1 is such that the curvature radius of the surface (the first surface) on the object side is positive.
(172) The configuration of the second lens L2 is such that the curvature radii of the surface (the third surface) on the object side and the surface (the fourth surface) on the image side both are positive.
(173) The configuration of the third lens L3 is such that the curvature radii of the surface (the fifth surface) on the object side and the surface (the sixth surface) on the image side both are negative.
(174) The configuration of the fourth lens L4 is such that the curvature radii of the surface (the seventh surface) on the object side and the surface (the eighth surface) on the image side both are positive.
(175) It is desirable for the arrangement between the imaging optical system 12 and the microlens array MLA (14) to be such that a demagnification ratio Nf when the microlens array MLA (14) demagnifies the image passing through the imaging optical system 12 is not less than 0.001 and not more than 0.87.
(176) Thus, the basic configuration of the main lens is made of the positive first lens L1, the negative second lens L2, the positive third lens L3, and the negative fourth lens L4. By such a configuration, a thin imaging lens 110 having an appropriate backfocus and a short total lens length is obtained.
(177) The number of lenses of the main lens is set to be four as a result of considering the performance as the highest priority and size reduction as a priority. In the case where the number of lenses of the main lens is two or less, it is difficult to reduce the field curvature; and the peripheral performance degrades. The performance is better in the case where the number of lenses of the main lens is three or more. On the other hand, the total length increases, which may cause the weight to increase. Accordingly, the size of the main lens is reduced and good peripheral performance is provided by using a four-lens configuration in which it is possible to reduce the field curvature and the distortion aberration.
(178) It is desirable for at least one surface of the surfaces (R1 to R8) of the first lens L1, the second lens L2, the third lens L3, and the fourth lens L4 included in the main lens to be an aspherical surface. Also, it is desirable for one surface on at least one selected from the object side and the image plane side to be an aspherical surface.
(179) By using an aspherical surface in the positive first lens L1, using an aspherical surface having a negative refractive power in the second lens L2, using an aspherical surface having a positive refractive power in the third lens L3, and using an aspherical surface having a negative refractive power in the fourth lens L4, an imaging lens can be obtained in which various aberrations and particularly astigmatic aberration and distortion aberration are corrected; the total length of the lens system is short; and the imaging magnification of the imaging on the imaging plane DT of the solid-state imaging element 16 has a demagnification ratio for an incident angle on the microlens array MLA (14) of 30 degrees or less.
(180) Further, by employing an aspherical surface in the third lens L3 having a positive refractive power and by appropriately disposing the spacing between the second lens L2 and the third lens L3 and the spacing between the third lens L3 and the fourth lens L4, various aberrations (comatic aberration, astigmatic aberration, and distortion aberration) of the screen peripheral portion distal to the optical axis can be corrected by utilizing the difference occurring between the transmission heights of the on-axis ray and the marginal ray.
(181) It is desirable for the first to fourth lenses L1 to L4 to be made of a glass material or a plastic material. Lenses that include a glass material and a plastic material also include lenses in which the surface of the plastic material is coated to prevent reflections and increase surface hardness.
(182) The lens is small; and in the production of small lenses, plastic materials can be manufactured by injection molding, etc., and are more suited to mass production than are glass materials. Further, plastic lenses are suited to mass production with low manufacturing costs.
(183) The aperture stop S adjusts the subject light amount passing through the microlens array MLA (14) and reaching the solid-state imaging element 16. The aperture stop S is disposed on the object side of the main lens. In other words, the aperture stop 5, the first lens L1, the second lens L2, the third lens L3, and the fourth lens L4 are disposed in the imaging lens 110 in order from the object side.
(184) In the imaging lens 110, the incident angle onto the microlens array MLA (14) is reduced because the aperture stop S is disposed furthest on the object side. That is, the distance from the imaging plane to the exit pupil position can be longer for the type in which the aperture stop S is disposed furthest on the object side than for a middle-stop type in which the aperture stop is provided between the first lens L1 and the third lens L3.
(185) In the case where the exit pupil is distal to the imaging plane, the chief ray of the light rays emitted from the final surface of the imaging lens 110 is incident on the microlens array MLA (14) at an angle that is nearly perpendicular, that is, the shift between the exit pupil of the imaging lens 110 and the exit pupils of the single lenses (the microlens units 14a) of the microlens array MLA (14) can be reduced; and good aberration performance can be ensured.
(186) The microlens array MLA (14) is disposed between the imaging optical system 12 and the solid-state imaging element 16. The image that passes through the microlens array MLA (14) is imaged on the solid-state imaging element 16 as a virtual image and is imaged at a demagnification ratio. Thereby, the original central performance and peripheral performance of the imaging lens 110 can be corrected to be even better.
(187) Microlens Array
(188) The microlens array MLA applied to the imaging lens 110 will now be described.
(189) FIG. 11 is a schematic plan view illustrating the arrangement of the microlens units.
(190) FIG. 12 to FIG. 13 are ray diagrams of the microlenses.
(191) As shown in FIG. 11, the microlens array MLA (14) has a lens optical system arrangement using the multiple microlens units 14a. The lens optical system arrangement is such that the light in the axis direction of each of the microlens units 14a reaches the same position of each segment for each field of view. In the multiple optical system arrangement, the multiple optical systems are disposed uniformly from the center of the multiple optical system arrangement and are disposed, for example, in a hexagonal arrangement such as that shown in FIG. 11. In the case where the multiple microlens units 14a are packed in a hexagonal arrangement without gaps, the configuration of the outer circumference of each of the microlens units 14a is a hexagon.
(192) The microlens array MLA (14) is formed of a refractive optical system. The microlens array MLA (14) is disposed between the imaging optical system 12 and the solid-state imaging element 16; and the imaging on the imaging element is at a virtual image magnification. The microlens array MLA (14) images light rays from the imaging optical system 12 having different angles of view on the solid-state imaging element 16. Because the microlens units 14a that are inside the microlens array MLA (14) are disposed in a hexagonal arrangement, the incident angle on the microlens unit 14a at the field-of-view periphery increases as the angle of view increases.
(193) FIG. 12 is a ray diagram when chief rays from the imaging optical system 12 are incident on the microlens array MLA (14) at an angle of 0 degrees.
(194) FIG. 13 is a ray diagram when chief rays from the imaging optical system 12 are incident on the microlens array MLA (14) at an angle of 30 degrees.
(195) The refractive optical system that is formed in the microlens array MLA (14) is disposed between the imaging optical system 12 and the solid-state imaging element 16 at the appropriate virtual image magnification and is configured to have the appropriate focal length and F-number so that the light rays outside the field of view from the imaging optical system 12 can reach the imaging element as efficiently as possible.
(196) In the imaging lens 110 according to the embodiment, the focal length and F-number of the microlens units 14a of the microlens array MLA (14) are set so that the light rays for which the incident angle of the chief rays on the image side are within 20 degrees to 30 degrees can efficiently reach the solid-state imaging element 16. As an example, Table 1 shows the specifications of a single lens (one microlens unit 14a) of the microlens array MLA (14) that images with a virtual image magnification of 0.5 times.
(197) The parameters recited in Table 1 mean the following.
(198) Nd is the d-line (587.6 nanometers (nm)) refractive index of the optical material of the lens.
(199) νd is the Abbe number of the optical material of the lens for the d-line.
(200) R is the effective radius (millimeters (mm)), i.e., the radius of the circular region through which the light rays passes.
(201) f is the focal length (mm).
(202) TABLE-US-00001 TABLE 1 SURFACE NUMBER RADIUS (RI) THICKNESS (DI) MATERIAL 0 OBJECT SURFACE INFINITY (∞) −0.17887 AIR 1 APERTURE STOP INFINITY (∞) 0.1500 SYNTHETIC QUARTZ (Nd = 1.45844) 2 INFINITY (∞) −0.03536 0.03829 AIR 3 IMAGE PLANE
(203) FIG. 14 is a ray diagram of a microlens.
(204) FIG. 14 is the ray diagram of a single lens of the microlens array MLA shown in Table 1 for a chief ray angle of 0 degrees.
(205) FIG. 15 shows aberration curves of the microlens.
(206) FIG. 15 is the aberration diagram (for the chief ray angle of 0 degrees) of the single lens of the microlens array MLA shown in Table 1.
(207) FIG. 16 is a ray diagram of the microlens.
(208) FIG. 16 is the ray diagram of the single lens of the microlens array MLA shown in Table 1 for a chief ray angle of 20 degrees.
(209) FIG. 17 shows aberration curves of the microlens.
(210) FIG. 17 is the aberration diagram (for the chief ray angle of 20 degrees) of the single lens of the microlens array MLA shown in Table 1.
(211) FIG. 18 is a ray diagram of the microlens.
(212) FIG. 18 is the ray diagram of the single lens of the microlens array MLA shown in Table 1 for a chief ray angle of 30 degrees.
(213) FIG. 19 shows aberration curves of the microlens.
(214) FIG. 19 is the aberration diagram (for the chief ray angle of 30 degrees) of the single lens of the microlens array MLA shown in Table 1.
(215) Condition Formulas of First Optical System (Imaging Optical System 12)
(216) Condition formulas of the imaging optical system 12 will now be described.
(217) As shown in FIG. 10, the imaging lens 110 according to the embodiment includes, in order from the object side toward the image plane side, the aperture stop S, the first lens L1 that has a positive refractive power and a configuration in which the curvature radius of the surface on the object side is positive, the second lens L2 that has a negative refractive power and a configuration in which the curvature radii of the object-side surface and the image-side surface both are positive, the third lens L3 that has a positive refractive power and is formed in a configuration in which the curvature radii of the object-side surface and the image-side surface both are negative, and the fourth lens L4 that has a negative refractive power and is formed in a configuration in which the curvature radii of the object-side surface and the image-side surface both are positive; and the microlens array MLA (14) and the solid-state imaging element 16 are disposed rearward of these lenses.
(218) In the imaging lens 110, the microlens array MLA (14) is disposed between the imaging optical system 12 and the solid-state imaging element 16. It is desirable for the magnification to be not less than 0.001 and not more than 0.87 in the case where the image formed by the imaging optical system 12 is to be demagnified by the microlens array MLA (14).
(219) In such an optical system, the imaging lens 110 satisfies Condition Formulas (1) to (5) recited below.
0.85≦f1/f<1.0  (1)
1.5<|f2|f<3.0  (2)
TL/f<1.3  (3)
1<(R7+R8)/(R7−R8)<5  (4)
0<D34/f<0.05  (5)
(220) In Condition Formulas (1) to (5) recited above, f is the focal length of the imaging optical system 12, f1 is the focal length of the first lens L1, f2 is the focal length of the second lens L2, f3 is the focal length of the third lens L3, TL is the distance between the aperture stop S and the imaging plane DT (the solid-state imaging element 16), R7 is the curvature radius of the seventh surface, R8 is the curvature radius of the eighth surface, and D34 is the air spacing distance along the optical axis Ox between the third lens L3 and the fourth lens L4.
(221) The basic characteristics of the lens configuration of the imaging lens 110 of the embodiment are made of the first lens L1 which has the large positive power, the second lens L2 which has the relatively small negative power, the third lens L3 which has the largest positive power, and the fourth lens L4 which has the large negative power on the side most proximal to the image; and the power arrangement is a positive-negative-positive-negative power arrangement and a so-called telephoto-type refractive power arrangement.
(222) Further, to correct the chromatic aberration, the imaging lens 110 has the characteristic of using the third lens L3 which has the large positive refractive power and the fourth lens L4 which has the large negative refractive power to perform achromatization of the chromatic aberration that occurs due to the first lens L1 which has the large positive refractive power and the second lens L2 which has the negative refractive power.
(223) Accordingly, the first lens L1 and the second lens L2 have the effect of mainly correcting the spherical aberration, the comatic aberration, and the chromatic aberration proximal to the optical axis; and the third lens L3 and the fourth lens L4 have the effect of mainly correcting the distortion aberration, which is an off-axis aberration, and controlling the off-axis chromatic aberration and the incident angle on the microlens array MLA (14).
(224) Condition Formula (1) and (2) regulate the optimal refractive power arrangement for obtaining good optical performance.
(225) Condition Formula (1) is a condition formula relating to the power of the first lens L1 for the combined focal length of the entire lens system. In the case where the power of the first lens L1 is strong and the conditions are below the lower limit of Condition Formula (1), the comatic aberration and spherical aberration of the upper light ray, the comatic aberration, and the chromatic aberration become large; the performance undesirably degrades; and therefore, correction is difficult; and the contrast of the entire screen decreases.
(226) On the other hand, in the case where the power of the first lens L1 is weak and the upper limit of Condition Formula (1) is exceeded, the backfocus becomes long; the total length of the lens system becomes large; compactness is lost; the comatic aberration of the light rays becomes large; and the performance undesirably degrades. Accordingly, it is difficult to reduce the total length of the imaging lens 110.
(227) In Condition Formula (1), it is more favorable for the range to be 0.85<f1/f<0.95, and even more favorable for the range to be 0.90<f1/f<0.95.
(228) Condition Formula (2) is a condition formula relating to the absolute value of the power of the second lens L2 for the combined focal length of the entire lens system. Condition Formula (2) regulates the negative power of the second lens L2. It is necessary for the power of the negative second lens L2 to correct the aberration occurring due to the positive lens of the first lens L1. In the case where the negative power of the second lens L2 is set to be strong, the performance undesirably degrades because the negative power is excessive with respect to the correction effect of the negative lens. In particular, the chromatic aberration at the optical axis and the chromatic aberration of the magnification degrade. Moreover, the incident angle onto the imaging plane becomes too large. Therefore, it is favorable to set the negative power of the second lens L2 to be relatively weak. Accordingly, it is favorable to satisfy Condition Formula (2).
(229) In the case where the power of the second lens L2 is strong and the conditions are below the lower limit of Condition Formula (2), the total length becomes long; the light ray height of the peripheral light rays becomes high; correction of the astigmatic aberration is difficult; and the contrast of the entire screen decreases. Moreover, the incident angle onto the solid-state imaging element 16 becomes large; and it is unfavorably difficult to ensure the telecentric characteristics on the image plane side.
(230) In the case where the upper limit of Condition Formula (2) is exceeded, the aberration correction balance of the on-axis aberrations and the off-axis aberrations degrades; and the off-axis aberrations cannot be corrected easily. Moreover, the backfocus becomes long; and it is difficult to reduce the total length of the imaging lens.
(231) In Condition Formula (2), it is more favorable for the range to be 1.5<|f2|/f<2.5, and even more favorable for the range to be 2.0<|f2|f<2.5.
(232) Condition Formula (3) regulates the total length of the lens system of the imaging optical system 12. In the case where the upper limit of Condition Formula (3) is exceeded, compactness is not possible because the total lens length becomes long. Accordingly, according to the configuration satisfying Condition Formula (3), it is easy to make the imaging lens smaller and thinner.
(233) In Condition Formula (3) it is more favorable when TL/f<1.2, and even more favorable when TL/f<1.0.
(234) Condition Formula (4) is a condition formula for appropriately setting the configuration of the negative fourth lens L4. Within the range shown in Condition Formula (4), the fourth lens L4 changes from a configuration in which the surface on the image side has a refractive power larger than the surface on the object side (a meniscus configuration having a negative refractive power and a convex surface facing the object side) to a biconcave configuration in which the surface on the object side has a refractive power larger than the surface on the image side.
(235) By setting the conditions to fall below the upper limit of Condition Formula (4), the spacing between the microlens array MLA (14) and the most protruding portion that juts furthest from the final surface of the fourth lens L4 can be ensured while making the total length and the backfocus short.
(236) On the other hand, by setting the conditions to exceed the lower limit of Condition Formula (4), the height of the on-axis rays and the off-axis light rays passing through the fourth lens L4 can be maintained appropriately, which is advantageous to correct the longitudinal chromatic aberration and the off-axis chromatic aberration.
(237) In Condition Formula (4), it is more favorable for the range to be 1<(R7+R8)/(R7−R8)<4, and even more favorable for the range to be 2<(R7+R8)/(R7−R8)<4.
(238) Condition Formula (5) is a condition formula that regulates the spacing between the third lens L3 and the fourth lens L4. By setting the conditions to fall below the upper limit of Condition Formula (5), the aberration correction balance between the on-axis aberrations and the off-axis aberrations is possible; and not only the correction of the off-axis aberrations but also the correction of the chromatic aberration is good. On the other hand, by setting the conditions to exceed the lower limit of Condition Formula (5), the spacing between the third lens L3 and the fourth lens L4 does not become too small, which is advantageous for the compactness of the total length of the lens.
(239) In Condition Formula (5), it is more favorable for the range to be 0<D34/f<0.04, and even more favorable for the range to be 0.01<D34/f<0.04.
(240) Also, in the imaging lens 110 according to the embodiment, it is desirable for the height position of the chief ray passing through the third lens L3 to satisfy Condition Formula (6) recited below.
0.3<hc(G3R)/(D1+D2+D3+D4+D5)<0.5  (6)
(241) In Condition Formula (6), hc(G3R) is the height at which the chief ray of the off-axis light rays of the maximum angle of view passes through the surface (the sixth surface) on the image side of the third lens L3. In other words, hc(G3R) is the distance between the optical axis Ox and the position where the chief ray of the off-axis light rays and the sixth surface intersect. D1+D2+D3+D4+D5 is the distance along the optical axis Ox from the aperture stop S to the surface (the sixth surface) on the image side of the third lens L3. D1 is the thickness along the optical axis Ox of the first lens L1. D2 is the air spacing along the optical axis Ox between the first lens L1 and the second lens L2. In other words, D2 is the product of the distance along the optical axis Ox between the first lens L1 and the second lens L2 and the refractive index of the region between the first lens L1 and the second lens L2. D3 is the thickness along the optical axis Ox of the second lens L2. D4 is the air spacing along the optical axis Ox between the second lens L2 and the third lens L3. In other words, D4 is the product of the distance along the optical axis Ox between the second lens L2 and the third lens L3 and the refractive index of the region between the second lens L2 and the third lens L3. D5 is the thickness along the optical axis Ox of the third lens L3.
(242) Here, Condition Formula (6) is a condition formula for controlling the height at which the off-axis chief rays pass through the third lens L3. Condition Formula (6) is the condition for preventing the occurrence of the chromatic aberration as much as possible when the off-axis light rays that pass through the imaging lens 110 are incident on the microlens array MLA (14); and Condition Formula (6) limits the configuration of the exit pupil of the off-axis light rays.
(243) In the case where the upper limit of Condition Formula (6) is exceeded and the height at which the chief ray of the off-axis light rays of the maximum angle of view passing through the surface (the sixth surface) on the image side of the third lens L3 becomes high, the incident height on the surface (the seventh surface) on the object side of the fourth lens L4 becomes high; and it is necessary to relax the refractive power of the surface (the seventh surface) on the object side of the fourth lens L4. Although the occurrence of the comatic aberration increases because the refractive power of this portion is weakened, the configuration of the exit pupil of the off-axis light rays does not change greatly.
(244) In the case where the conditions fall below the lower limit of Condition Formula (6), the light ray height at the surface (the seventh surface) on the object side of the fourth lens L4 decreases; and it is necessary to increase the refractive power of the light rays at the fourth lens L4. Because the refractive power of this portion is increased, it is difficult to ensure the incident angle of the light rays toward the prescribed image height, i.e., the CRA (Chief Ray Angle (the incident angle of the chief ray onto the image plane)). Because it is necessary to reduce the positive refractive power of the third lens L3 to ensure the incident height on the fourth lens L4, a large comatic aberration of the off-axis light rays occurs; and the configuration of the exit pupil of the off-axis light rays undesirably changes greatly.
(245) In Condition Formula (6), it is more favorable for the range to be 0.3<hc(G3R)/(D1+D2+D3+D4+D5)<0.45, and even more favorable for the range to be 0.35<hc(G3R)/(D1+D2+D3+D4+D5)<0.45.
(246) The configuration of the exit pupil is the configuration of the off-axis light rays at the exit pupil plane of the imaging optical system 12. The exit pupil plane is, for example, the plane at which the exit pupil of the imaging optical system 12 is imaged. The configuration of the exit pupil is, for example, treated as an ellipse. In such a case, the configuration of the exit pupil has a first diameter and a second diameter. The first diameter is the diameter along the first direction (the X-direction) in the exit pupil plane of the exit pupil. The second diameter is the diameter along the second direction (the Y-direction) in the exit pupil plane of the exit pupil.
(247) In the imaging lens 110 according to the embodiment, it is desirable for the exit pupil configuration at the position of the exit pupil to satisfy Condition Formula (7) recited below.
0≦p<0.3  (7)
(248) In Condition Formula (7), ρ is the flattening. The flattening ρ is ρ=1−b/a|. a is the radius in the first direction orthogonal to the optical axis of the off-axis light rays passing through the exit pupil at the exit pupil position. b is the radius in the second direction (the direction orthogonal to the first direction) orthogonal to the optical axis of the off-axis light rays passing through the exit pupil at the exit pupil position.
(249) a is ½ times the first diameter. When the exit pupil is treated as substantially a circle or an ellipse, the first diameter is the major diameter of the length of the pupil at the exit pupil position. The radius a is expressed by a=hx(EXTPURX).
(250) b is ½ times the second diameter. When the exit pupil is treated as substantially a circle or an ellipse, the second diameter is the minor diameter of the length of the pupil at the exit pupil position. The radius b is expressed by b=(hy(EXTPiUR)−hy(EXTPiDW))/2.
(251) h(EXTPiCR) is the height at which the chief ray of the off-axis light rays passes through the exit pupil plane.
(252) h(EXTPiUR) is the height at which the upper light ray of the off-axis light rays passes through the exit pupil plane.
(253) h(EXTPiDW) is the height at which the lower light ray of the off-axis light rays passes through the exit pupil plane.
(254) hx(EXTPURX) is the length in the depth direction of the light rays in the plane perpendicular to the chief ray of the off-axis light rays that pass through the exit pupil plane. hx(EXTPURX) is ½ times the length along the first direction (the X-direction) of the off-axis light rays L23 in the exit pupil plane.
(255) For example, hy(EXTPiUR) is the height in the second direction at which the upper light ray of the off-axis light rays passes through the exit pupil plane. hy(EXTPiUR) is the distance along the second direction (the Y-direction) between the optical axis Ox and the position where the upper light ray L23u passes through the exit pupil plane.
(256) hy(EXTPiDW) is the height in the second direction at which the lower light ray of the off-axis light rays passes through the exit pupil plane. hy(EXTPiDW) is the distance along the second direction between the optical axis Ox and the position where the lower light ray L23d passes through the exit pupil plane.
(257) Condition Formula (7) is a condition formula for the configuration of the exit pupil at the position of the exit pupil of the imaging lens 110 according to the embodiment.
(258) When the light rays from the imaging optical system 12 is demagnified and imaged onto the solid-state imaging element 16 by the microlens array MLA (14), it is ideal for the configuration of the exit pupil of the imaging optical system 12 and the configuration of the entrance pupil of the single lens on the microlens array MLA (14) to match so that the light rays efficiently reaches the solid-state imaging element 16.
(259) However, actually, because the arrangement of the single lenses of the microlens array MLA (14) has hexagonal packing density, even if single lens centers on the microlens array MLA (14) are aligned with the center of the solid-state imaging element 16, the chief ray of the off-axis light rays that has a large angle of view has a large incident angle with respect to the optical axes of the single lenses of the microlens array MLA (14) and is incident at a tilt of 20 degrees to 30 degrees with respect to the optical axis of the microlens array MLA (14); and therefore, it is difficult to align the entrance pupil position of the microlens array MLA (14) and the exit pupil position of the imaging optical system 12.
(260) The pupil configuration of the off-axis light rays that is emitted tilted with respect to the imaging optical system 12 is an ellipse (a configuration such as a laterally-long cat's eye) due to the effect of vignetting. To cause the off-axis light rays from the imaging optical system 12 to be incident efficiently on the single lenses of the microlens array MLA (14) as much as possible, it is necessary for the configuration of the exit pupil from the imaging optical system 12 to be a configuration as close to a circle as possible. Condition Formula (8) regulates such a pupil configuration.
(261) In the case where the upper limit of Condition Formula (7) is exceeded, the configuration of the exit pupil of the imaging optical system 12 shifts greatly from the configuration of the exit pupil of the single lenses of the microlens array MLA (14). Therefore, it is difficult to cause the light rays to pass through the microlens array MLA (14) and efficiently reach the solid-state imaging element 16.
(262) In Condition Formula (7), it is more favorable for the range to be 0≦ρ<0.2, and even more favorable for the range to be 0≦ρ<0.1.
(263) In the imaging lens 110 according to the embodiment, it is desirable for Condition Formula (8) recited below to be satisfied.
0≦ν1−ν2  (8)
(264) In Condition Formula (8), ν1 is the Abbe number of the first lens L1; and ν2 is the Abbe number of the second lens L2.
(265) Condition Formula (8) regulates the Abbe numbers of the materials included in the positive first lens L1 and the negative second lens L2. By satisfying Condition Formula (8), it is possible to correct the chromatic aberration at the optical axis and the off-axis chromatic aberration of the magnification.
(266) The imaging lens 110 according to the embodiment may be configured to satisfy Condition Formula (9) recited below.
0°≦αi≦30°  (9)
(267) In Condition Formula (9), αi is the incident angle of the chief ray of the off-axis light rays onto the imaging plane DT at the maximum angle of view (the maximum image height).
(268) In the imaging lens 110 according to the embodiment, in the case where the solid-state imaging element 16 and the microlens array MLA (14) are used in combination, when the off-axis light rays that is emitted from the imaging optical system 12 is incident at a large angle with respect to the microlens array MLA (14) and passes through the microlens array MLA (14) to be imaged on the solid-state imaging element 16, the angle of view of the off-axis light rays that can be tolerated by the microlens array MLA (14) undesirably shifts greatly; and the brightness of the image is undesirably different between the image central portion and the image peripheral portion. When the incident angle on the microlens array MLA (14) is small, this problem is reduced, but the total length of the optical system undesirably becomes large. Therefore, it is favorable to satisfy Condition Formula (9).
(269) Further, the imaging lens 110 may be configured to satisfy Condition Formula (10), (11), and (12) recited below.
0.4<|R4/f|<0.8  (10)
10<|R2/R1|<30  (11)
0.2<|R6|/f<0.6  (12)
(270) In Condition Formula (10), R4 is the curvature radius of the surface (the fourth surface) on the image side of the second lens L2; and f is the focal length of the imaging optical system 12. Condition Formula (10) is the condition for appropriately setting the curvature radius of the surface (the fourth surface) on the image side of the second lens L2. By setting the surface (the fourth surface) on the image side of the second lens L2 to be a strongly diverging surface to satisfy Condition Formula (10), the longitudinal chromatic aberration occurring due to the first lens L1 having the positive refractive power can be favorably corrected by the second lens L2. Also, by setting the conditions to exceed the lower limit of Condition Formula (10), the chromatic aberration can be favorably corrected while maintaining a small Petzval sum.
(271) In Condition Formula (10), it is more favorable for the range to be 0.4<|R4/f|<0.7, and even more favorable for the range to be 0.5<|R4/f|<0.7.
(272) In Condition Formula (11), Ri is the curvature radius of the surface (the first surface) on the object side of the first lens L1; and R2 is the curvature radius of the surface (the second surface) on the image side of the first lens L1. Condition Formula (11) is a condition formula for the configuration of the first lens L1 to correct mainly the spherical aberration. Accordingly, in the case where the upper limit of Condition Formula (11) is exceeded, a large negative spherical aberration occurs; and correction by the lenses disposed rearward of the first lens L1 is difficult. Moreover, the comatic aberration becomes excessive. Although it is advantageous for the off-axis aberration correction when the conditions fall below the lower limit of Condition Formula (11), it is difficult to correct the excessive spherical aberration that occurs at the surface (the second surface) on the image side of the first lens L1.
(273) In Condition Formula (11), it is more favorable for the range to be 10<|R2/R1|<20, and even more favorable for the range to be 15<|R2/R1|<20.
(274) In Condition Formula (12), R6 is the curvature radius of the surface (the sixth surface) on the image side of the third lens L3; and f is the focal length of the imaging optical system 12. Condition Formula (12) is a condition formula relating to the configuration of the third lens L3. It is necessary for the third lens L3 to have a slightly positive meniscus configuration in which the convex surface faces the image side. By setting the third lens L3 to have a slightly positive refractive power, the correction of the off-axis aberrations can be performed while reducing the refractive powers of the first lens L1 and the second lens L2.
(275) In the case where the upper limit of Condition Formula (12) is exceeded, the incident angle on the microlens array MLA (14) cannot be ensured at 0° to 30° because the off-axis chief ray angle becomes too low and the fourth lens L4 is uncorrectable. In the case where the conditions fall below the lower limit of Condition Formula (12), the incident angle on the microlens array MLA (14) can be ensured at 0° to 30°; but the off-axis comatic aberration increases; and the performance degrades.
(276) In Condition Formula (12), it is more favorable for the range to be 0.2<|R6|/f<0.5, and even more favorable for the range to be 0.3<|R6|/f<0.5.
(277) Also, the imaging lens 110 may be configured to satisfy Condition Formula (13) recited below.
0.3<|R4/R3|<0.7  (13)
(278) In Condition Formula (13), R3 is the curvature radius of the surface (the third surface) on the object side of the second lens L2; and R4 is the curvature radius of the surface (the fourth surface) on the image side of the second lens L2. Condition Formula (13) is a condition formula for setting the ratio of the curvature radius of the surface (the fourth surface) on the image side of the second lens L2 and the curvature radius of the surface (the third surface) on the object side.
(279) In the case where the upper limit of Condition Formula (13) is exceeded, the aberration correction of the off-axis light rays due to the refractive power of the third lens and the fourth lens is insufficient; and it is difficult to realize the performance. Conversely, in the case where the conditions fall below the lower limit, the curvature radius of the image-side surface of the second lens becomes small; and therefore, the aberration correction of the off-axis light rays and particularly the comatic aberration is insufficient; and correction by the refractive powers of the third lens and the fourth lens is difficult. To perform the correction, not only are the refractive powers of the third lens and the fourth lens corrected but also the lens spacing is adjusted to control the incident height of the light rays; and the total length undesirably lengthens.
(280) In Condition Formula (13), it is more favorable for the range to be 0.3<|R4/R3|<0.6, and even more favorable for the range to be 0.4<|R4/R3|<0.6.
(281) Thus, according to the imaging lens 110 of the embodiment and the solid state imaging device 1 that includes the imaging lens 110, a low number of lenses and a simple lens configuration are possible; high performance such as the F-number being brighter, etc., can be achieved; and the lens system itself can be compact. Also, both a high-precision range image and a good visible image can be acquired.
(282) The imaging lens 110 and the solid state imaging device 1 according to the embodiment are applicable to various electronic devices such as, for example, a portable terminal such as a mobile telephone, a tablet terminal, a digital camera, or the like, a video device, an industrial robot, a robot arm, a medical device such as an endoscope, etc.
(283) A numerical example of the imaging optical system 12 will now be described as an example.
(284) First Example
(285) FIG. 20 illustrates the configuration of an imaging lens according to a first example.
(286) FIG. 21 and FIG. 22 are various aberration diagrams of the imaging lens according to the first example.
(287) FIG. 23 illustrates the exit pupil position of the imaging lens according to the first example.
(288) FIG. 24 illustrates the configurations and numerical values of the exit pupils of the imaging lens according to the first example.
(289) Table 2 recited below shows the curvature radius Ri, the spacing Di, the refractive index nd, and the dispersion value νd for the surfaces of the imaging optical system 12 according to the first example.
(290) TABLE-US-00002 TABLE 2 f 4.88 mm F-NUMBER = 2.2 ω = 30.4° SURFACE Ri Di nd νd APERTURE STOP(s) INFINITY 0.00000 1 2.12473 0.94496 1.51956 64.00 2 35.44602 0.15571 3 5.82115 0.48504 1.63193 23.33 4 3.05136 0.76322 5 −5.54887 0.85000 1.54413 55.98 6 −1.47815 0.06849 7 19.78671 0.79416 1.53438 56.20 8 1.55091 1.23784 9 INFINITY 0.15000 1.45844 67.83 (MLA) 10  INFINITY 0.3000
(291) The following is the aspherical surface data of the imaging optical system 12 according to the first example.
(292) First Surface:
(293) K=−1.9950652
(294) a4=0.018367277
(295) a6=−0.01144917
(296) a8=0.00184325
(297) a10=−0.00237814
(298) a12=−0.00043284
(299) a14=−0.00035181
(300) Second Surface:
(301) K=−1701.21745
(302) a4=−0.06279352
(303) a6=−0.01766232
(304) a8=0.015362595
(305) a10=−0.00412161
(306) a12=−0.00055743
(307) Third Surface:
(308) K=2.992484
(309) a4=−0.06911947
(310) a6=0.010362833
(311) a8=−0.03495753
(312) a10=0.056227525
(313) a12=−0.02630633
(314) a14=0.004111307
(315) Fourth Surface:
(316) K=−0.259497
(317) a4=0.002537177
(318) a6=0.005646072
(319) a8=−0.00933221
(320) a10=0.005958687
(321) a12=0.007204493
(322) a14=−0.00347005
(323) Fifth Surface:
(324) K=12.312724
(325) a4=0.061258053
(326) a6=−0.01945500
(327) a8=0.014163829
(328) a10=−0.00577455
(329) a12=0.000324330
(330) a14=0.000246559
(331) Sixth Surface:
(332) K=−5.3536684
(333) a4=−0.02292847
(334) a6=0.019427301
(335) a8=0.001744590
(336) a10=−0.00139355
(337) a12=−0.00002229
(338) a14=0.000029414
(339) Seventh Surface:
(340) K=80.9860320
(341) a4=−0.07366563
(342) a6=0.007658314
(343) a8=0.004073979
(344) a10=−0.00157351
(345) a12=0.000186398
(346) a14=−0.00000822
(347) Eighth Surface:
(348) K=−7.16090373
(349) a4=−0.05162849
(350) a6=0.013487546
(351) a8=−0.00312376
(352) a10=0.000411202
(353) a12=−0.00002234
(354) a14=−0.00000083
(355) f1/f=0.880
(356) |f2|/f=2.227
(357) TL/f=1.177
(358) (R7+R8)/(R7−R8)=1.726
(359) D34/f=0.014
(360) hc(G3R)/(D1+D2+D3+D4+D5)=0.427
(361) ρ=0.069
(362) ν1−ν2=64−23.3=40.7
(363) CRA (incident angle of chief ray onto image plane) (angle of view of 31 degrees)=26.0°
(364) |R4/f|=0.624
(365) |R2/R1|=16.682
(366) |R6/f|=0.302
(367) |R4/R3|=0.524
(368) As described below, Condition Formulas (1) to (13) recited above are satisfied in the example. As recited above, it can be seen that the imaging optical system 12 according to the first example has good performance.
(369) Second Example
(370) FIG. 25 illustrates the configuration of an imaging lens according to a second example.
(371) FIG. 26 and FIG. 27 are various aberration diagrams of the imaging lens according to the second example.
(372) FIG. 28 illustrates the exit pupil position of the imaging lens according to the second example.
(373) FIG. 29 illustrates the configurations and numerical values of the exit pupils of the imaging lens according to the second example.
(374) Table 3 recited below shows the curvature radius Ri, the spacing Di, the refractive index nd, and the dispersion value νd for the surfaces of the imaging optical system 12 according to the second example.
(375) TABLE-US-00003 TABLE 3 f 4.85 mm F-NUMBER = 2.2 ω = 30.6° SURFACE Ri Di nd νd APERTURE STOP(s) INFINITY 0.00000 1 2.16866 0.92357 1.53996 59.46 2 36.32032 0.13704 3 6.10185 0.55805 1.63193 23.33 4 3.02017 0.85121 5 −5.48489 0.85000 1.54414 55.99 6 −1.67118 0.12831 7 11.54043 0.85000 1.53438 56.20 8 1.66764 1.02915 9 INFINITY 0.15000 1.45844 67.83 (MLA) 10  INFINITY 0.30000
(376) The aspherical surface data of the imaging optical system 12 according to the second example is as follows.
(377) First Surface:
(378) K=−2.06799522
(379) a4=0.01855843
(380) a6=−0.01006203
(381) a8=0.0088306
(382) a10=−0.00260269
(383) a12=−0.00052668
(384) a14=−0.00029830
(385) Second Surface:
(386) K=−1191.139073
(387) a4=−0.06291462
(388) a6=−0.01799747
(389) a8=0.01562652
(390) a10=−0.00393719
(391) a12=−0.00066197
(392) Third Surface:
(393) K=1.64476863
(394) a4=−0.06988057
(395) a6=0.01005532
(396) a8=−0.03522801
(397) a10=0.05607947
(398) a12=−0.02630614
(399) a14=0.00415417
(400) Fourth Surface:
(401) K=−0.31819915
(402) a4=0.0247241
(403) a6=0.00553316
(404) a8=−0.00922980
(405) a10=0.00594848
(406) a12=0.00716690
(407) a14=−0.00351395
(408) Fifth Surface:
(409) K=11.67747158
(410) a4=0.05294032
(411) a6=−0.01959305
(412) a8=0.01415234
(413) a10=−0.00567885
(414) a12=0.00035168
(415) a14=0.00023475
(416) Sixth Surface:
(417) K=−5.55271877
(418) a4=−0.02442981
(419) a6=0.01881547
(420) a8=0.00180048
(421) a10=−0.00137555
(422) a12=−0.00001613
(423) a14=0.00003129
(424) Seventh Surface:
(425) K=8.33844106
(426) a4=−0.06882487
(427) a6=0.00915850
(428) a8=0.00417992
(429) a10=−0.00156627
(430) a12=0.00019003
(431) a14=−0.00000773
(432) Eighth Surface:
(433) K=−5.96611795
(434) a4=−0.05156994
(435) a6=0.01412112
(436) a8=−0.00324227
(437) a10=0.00039506
(438) a12=−0.00002137
(439) a14=−1.0311×10.sup.−7
(440) f1/f=0.871
(441) |f2|/f=2.09
(442) TL/f=1.19
(443) (R7+R8)/(R7−R8)=1.876
(444) D34/f=0.026
(445) hc(G3R)/(D1+D2+D3+D4+D5)=0.442
(446) ρ=0.0071
(447) ν1−ν2=59.46−23.33=36.13
(448) CRA (incident angle of chief ray onto image plane) (angle of view of 31 degrees)=22.6°
(449) |R4/f|=0.621
(450) |R2/R1|=16.74
(451) |R6/f|=0.344
(452) R4/R3=0.495
(453) As described below, Condition Formulas (1) to (13) recited above are satisfied in the example. As recited above, it can be seen that the imaging optical system 12 according to the second example has good performance.
(454) Third Example
(455) FIG. 30 illustrates the configuration of an imaging lens according to a third example.
(456) FIG. 31 and FIG. 32 are various aberration diagrams of the imaging lens according to the third example.
(457) FIG. 33 illustrates the exit pupil position of the imaging lens according to the third example.
(458) FIG. 34 illustrates the configurations and numerical values of the exit pupils of the imaging lens according to the third example.
(459) Table 4 recited below shows the curvature radius Ri, the spacing Di, the refractive index nd, and the dispersion value νd for the surfaces of the imaging optical system 12 according to the third example.
(460) TABLE-US-00004 TABLE 4 f 4.89 mm F-NUMBER = 2.2 ω = 30.4° SURFACE Ri Di nd νd APERTURE STOP(s) INFINITY 0.00000 1 2.15005 0.95372 1.52305 65.93 2 44.43164 0.16829 3 5.81997 0.47848 1.63193 23.33 4 3.33123 0.84775 5 −5.52235 0.85386 1.54414 55.99 6 −1.78090 0.18307 7 29.64786 0.86830 1.53438 56.20 8 1.76169 0.92610 9 INFINITY 0.15000 1.45844 67.83 (MLA) 10  INFINITY 0.30000
(461) The aspherical surface data of the imaging optical system 12 according to the third example is as follows.
(462) First Surface:
(463) K=−2.10559837
(464) a4=0.01790709
(465) a6=−0.01092953
(466) a8=0.00179489
(467) a10=−0.00249962
(468) a12=−0.00047405
(469) a14=−0.00030073
(470) Second Surface:
(471) K=−2500.419876
(472) a4=−0.06338023
(473) a6=−0.01795624
(474) a8=0.01539966
(475) a10=−0.00404648
(476) a12=−0.00055268
(477) Third Surface:
(478) K=2.80849001
(479) a4=−0.06895896
(480) a6=0.01016882
(481) a8=−0.03499867
(482) a10=0.05620004
(483) a12=−0.02629145
(484) a14=0.00413838
(485) Fourth Surface:
(486) K=−0.38744864
(487) a4=0.002211225
(488) a6=0.00588465
(489) a8=−0.00932198
(490) a10=0.00594414
(491) a12=0.00727966
(492) a14=−0.00340137
(493) Fifth Surface:
(494) K=11.97621036
(495) a4=0.05769052
(496) a6=−0.01962753
(497) a8=0.01430996
(498) a10=−0.00570530
(499) a12=0.00032445
(500) a14=0.00021721
(501) Sixth Surface:
(502) K=−6.03303296
(503) a4=−0.01901123
(504) a6=0.01957884
(505) a8=0.00178096
(506) a10=−0.00139782
(507) a12=−0.00002293
(508) a14=0.00002969
(509) Seventh Surface:
(510) K=152.03688902
(511) a4=−0.07285680
(512) a6=0.00886396
(513) a8=0.00422735
(514) a10=−0.00155662
(515) a12=0.00019118
(516) a14=−0.00000735
(517) Eighth Surface:
(518) K=−6.5576775
(519) a4=−0.04916767
(520) a6=0.01335533
(521) a8=−0.00326096
(522) a10=0.00041292
(523) a12=−0.00002112
(524) a14=−5.2321×10.sup.−7
(525) f1/f=0.875
(526) |f2|/f=2.72
(527) TL/f=1.17
(528) (R7+R8)/(R7−R8)=1.952
(529) D34/f=0.037
(530) hc(G3R)/(D1+D2+D3+D4+D5)=0.436
(531) ρ=0.058
(532) ν1−ν2=59.46−23.33=36.13
(533) CRA (incident angle of chief ray onto image plane) (angle of view of 31 degrees)=23.9°
(534) |R4/f|=0.680
(535) |R2/R1|=20.67
(536) |R6/f|=0.363
(537) R4/R3=0.572
(538) As described below, Condition Formulas (1) to (13) recited above are satisfied in the example. As recited above, it can be seen that the imaging optical system 12 according to the third example has good performance.
(539) Fourth Example
(540) FIG. 35 illustrates the configuration of an imaging lens according to a fourth example.
(541) FIG. 36 and FIG. 37 are various aberration diagrams of the imaging lens according to the fourth example.
(542) FIG. 38 illustrates the exit pupil position of the imaging lens according to the fourth example.
(543) FIG. 39 illustrates the configurations and numerical values of the exit pupils of the imaging lens according to the fourth example.
(544) Table 5 recited below shows the curvature radius Ri, the spacing Di, the refractive index nd, and the dispersion value νd for the surfaces of the imaging optical system 12 according to the fourth example.
(545) TABLE-US-00005 TABLE 5 f 4.93 mm F-NUMBER = 2.2 ω = 30.2° SURFACE Ri Di nd νd APERTURE STOP(s) INFINITY 0.00000 1 2.14541 0.94800 1.52305 65.93 2 40.71011 0.16516 3 5.71921 0.51322 1.63193 23.33 4 3.12022 0.85012 5 −5.54972 0.84700 1.54414 55.99 6 −1.62274 0.11058 7 29.74853 0.85000 1.53438 56.20 8 1.67135 1.03763 9 INFINITY 0.15000 1.45844 67.83 (MLA) 10  INFINITY 0.30000
(546) The aspherical surface data of the imaging optical system 12 according to the fourth example is as follows.
(547) First Surface:
(548) K=−2.06623255
(549) a4=0.01822393
(550) a6=−0.01085354
(551) a8=0.00188490
(552) a10=−0.00245483
(553) a12=−0.00043959
(554) a14=−0.00028741
(555) Second Surface:
(556) K=−1537.779839
(557) a4=−0.06286657
(558) a6=−0.01759363
(559) a8=0.01556027
(560) a10=−0.00401635
(561) a12=−0.00057226
(562) Third Surface:
(563) K=2.92759964
(564) a4=−0.06914205
(565) a6=0.01014577
(566) a8=−0.03502288
(567) a10=0.05620738
(568) a12=−0.02630101
(569) a14=0.00412961
(570) Fourth Surface:
(571) K=−0.33630643
(572) a4=0.0200859
(573) a6=0.00584415
(574) a8=−0.00923723
(575) a10=0.00604630
(576) a12=0.00729959
(577) a14=−0.00342400
(578) Fifth Surface:
(579) K=11.92735031
(580) a4=0.05949131
(581) a6=−0.01958334
(582) a8=0.01424430
(583) a10=−0.00572067
(584) a12=0.00031796
(585) a14=0.00023355
(586) Sixth Surface:
(587) K=−5.5030911
(588) a4=−0.02034009
(589) a6=0.01956502
(590) a8=0.00171775
(591) a10=−0.00139833
(592) a12=−0.00002347
(593) a14=0.00002889
(594) Seventh Surface:
(595) K=162.71849784
(596) a4=−0.07399224
(597) a6=0.00838768
(598) a8=0.00423250
(599) a10=−0.00155044
(600) a12=0.00019142
(601) a14=−0.00000722
(602) Eighth Surface:
(603) K=−6.89961928
(604) a4=−0.05099172
(605) a6=0.01323246
(606) a8=−0.00322848
(607) a10=0.00041344
(608) a12=−0.00002138
(609) a14=−6.2154×10.sup.−7
(610) f1/f=0.87
(611) |f2|/f=2.39
(612) TL/f=1.17
(613) (R7+R8)/(R7−RB)=1.826
(614) D34/f=0.022
(615) hc(G3R)/(D1+D2+D3+D4+D5)=0.433
(616) ρ=0.0597
(617) ν1−ν2=65.93−23.33=42.6
(618) CRA (incident angle of chief ray onto image plane) (angle of view of 31 degrees)=24.2°
(619) |R4/f|=0.632
(620) |R2/R1|=18.975
(621) |R6/f|=0.329
(622) |R4/R3|=0.546
(623) As described below, Condition Formulas (1) to (13) recited above are satisfied in the example. As recited above, it can be seen that the imaging optical system 12 according to the fourth example has good performance.
(624) Fifth Example
(625) FIG. 40 illustrates the configuration of an imaging lens according to a fifth example.
(626) FIG. 41 and FIG. 42 are various aberration diagrams of the imaging lens according to the fifth example.
(627) FIG. 43 illustrates the exit pupil position of the imaging lens according to the fifth example.
(628) FIG. 44 illustrates the configurations and numerical values of the exit pupils of the imaging lens according to the fifth example.
(629) Table 6 recited below shows the curvature radius Ri, the spacing Di, the refractive index nd, and the dispersion value νd for the surfaces of the imaging optical system 12 according to the fifth example.
(630) TABLE-US-00006 TABLE 6 f 4.92 mm F-NUMBER = 2.2 ω = 30.2° SURFACE Ri Di nd νd APERTURE STOP(s) INFINITY 0.00000 1 2.14090 0.94566 1.52305 65.93 2 40.04468 0.16293 3 5.70095 0.51949 1.63193 23.33 4 3.04405 0.83755 5 −5.55119 0.85000 1.54414 55.99 6 −1.54678 0.08162 7 30.50617 0.85000 1.53438 56.20 8 1.61182 1.08006 9 INFINITY 0.15000 1.45844 67.83 (MLA) 10  INFINITY 0.30000
(631) The aspherical surface data of the imaging optical system 12 according to the fifth example is as follows.
(632) First Surface:
(633) K=−2.04627602
(634) a4=0.01838968
(635) a6=−0.01078306
(636) a8=0.00192696
(637) a10=−0.00243825
(638) a12=−0.00043368
(639) a14=−0.00028246
(640) Second Surface:
(641) K=−1192.242224
(642) a4=−0.06264369
(643) a6=−0.01746845
(644) a8=0.01563480
(645) a10=−0.00399775
(646) a12=−0.00058435
(647) Third Surface:
(648) K=2.85594182
(649) a4=−0.0692129
(650) a6=0.01014782
(651) a8=−0.03499995
(652) a10=0.05621884
(653) a12=−0.02629550
(654) a14=0.00412139
(655) Fourth Surface:
(656) K=−0.35238878
(657) a4=0.0193694
(658) a6=0.00573904
(659) a8=−0.00923739
(660) a10=0.00605303
(661) a12=0.00729970
(662) a14=−0.00342149
(663) Fifth Surface:
(664) K=11.94301714
(665) a4=0.06020103
(666) a6=−0.01953985
(667) a8=0.01418102
(668) a10=−0.00574968
(669) a12=0.00031443
(670) a14=0.00023843
(671) Sixth Surface:
(672) K=−5.32922193
(673) a4=−0.02118297
(674) a6=0.01953100
(675) a8=0.00172252
(676) a10=−0.00139787
(677) a12=−0.00002394
(678) a14=0.00002851
(679) Seventh Surface:
(680) K=174.8609872
(681) a4=−0.07330453
(682) a6=0.00833323
(683) a8=0.00422176
(684) a10=−0.00155095
(685) a12=0.00019155
(686) a14=−0.00000715
(687) Eighth Surface:
(688) K=−7.1454874
(689) a4=−0.05119959
(690) a6=0.01323256
(691) a8=−0.00322993
(692) a10=0.00041346
(693) a12=−0.00002141
(694) a14=−6.3325×10.sup.−7
(695) f1/f=0.871
(696) |f2|/f=2.27
(697) TL/f=1.17
(698) (R7+R8)/(R7−R8)=1.773
(699) D34/f=0.017
(700) hc(G3R)/(D1+D2+D3+D4+D5)=0.432
(701) ρ=0.044
(702) ν1−ν2=65.93−23.33=42.6
(703) CRA (incident angle of chief ray onto image plane) (angle of view of 31 degrees)=24.1°
(704) |R4/f|=0.62
(705) |R2/R1|=18.704
(706) |R6/f|=0.314
(707) R4/R3=0.534
(708) As described below, Condition Formulas (1) to (13) recited above are satisfied in the example. As recited above, it can be seen that the imaging optical system 12 according to the fifth example has good performance.
(709) Sixth Example
(710) FIG. 45 illustrates the configuration of an imaging lens according to a sixth example.
(711) FIG. 46 and FIG. 47 are various aberration diagrams of the imaging lens according to the sixth example.
(712) FIG. 48 illustrates the exit pupil position of the imaging lens according to the sixth example.
(713) FIG. 49 illustrates the configurations and numerical values of the exit pupils of the imaging lens according to the sixth example.
(714) Table 7 recited below shows the curvature radius Ri, the spacing Di, the refractive index nd, and the dispersion value νd for the surfaces of the imaging optical system 12 according to the sixth example.
(715) TABLE-US-00007 TABLE 7 f 4.86 mm F-NUMBER = 2.2 ω = 30.6° SURFACE Ri Di nd νd APERTURE STOP(s) INFINITY 0.00000 1 2.18594 0.98245 1.54414 55.98 2 62.07713 0.15503 3 6.14648 0.44849 1.63193 23.33 4 3.05749 0.80591 5 −5.51893 0.88207 1.54413 55.98 6 −1.47215 0.06407 7 23.17694 0.79186 1.53438 56.20 8 1.53405 1.15637 9 INFINITY 0.15000 1.45844 67.83 (MLA) 10  INFINITY 0.30000
(716) The aspherical surface data of the imaging optical system 12 according to the sixth example is as follows.
(717) First Surface:
(718) K=−2.07392069
(719) a4=0.01787130
(720) a6=−0.01135135
(721) a8=0.00202324
(722) a10=−0.00227321
(723) a12=−0.00041114
(724) a14=−0.00038203
(725) Second Surface:
(726) K=−1732.25993
(727) a4=−0.06294481
(728) a6=−0.01786001
(729) a8=0.01531758
(730) a10=−0.00404588
(731) a12=−0.00044407
(732) Third Surface:
(733) K=3.12156320
(734) a4=−0.06908884
(735) a6=0.01053542
(736) a8=−0.03486516
(737) a10=0.05625665
(738) a12=−0.02629561
(739) a14=0.00412059
(740) Fourth Surface:
(741) K=−0.06758017
(742) a4=0.00353160
(743) a6=0.00617328
(744) a8=−0.00910029
(745) a10=0.00606197
(746) a12=0.00725369
(747) a14=−0.00344835
(748) Fifth Surface:
(749) K=12.48362898
(750) a4=0.06149396
(751) a6=−0.01933284
(752) a8=0.01415655
(753) a10=−0.00579223
(754) a12=0.00032084
(755) a14=0.00025107
(756) Sixth Surface:
(757) K=−5.43637748
(758) a4=−0.02276699
(759) a6=0.01935475
(760) a8=0.00171344
(761) a10=−0.00140564
(762) a12=−0.00002822
(763) a14=0.00002629
(764) Seventh Surface:
(765) K=102.12923568
(766) a4=−0.07425301
(767) a6=0.00786627
(768) a8=0.00414421
(769) a10=−0.00155612
(770) a12=0.00019134
(771) a14=−0.00000650
(772) Eighth Surface:
(773) K=−7.31317716
(774) a4=−0.05236823
(775) a6=0.01328854
(776) a8=−0.00322200
(777) a10=0.00041276
(778) a12=−0.00002174
(779) a14=−0.00000070
(780) f1/f=0.852
(781) |f2|/f=2.099
(782) TL/f=1.18
(783) (R7+R8)/(R7−R8)=1.727
(784) D34/f=0.013
(785) hc(G3R)/(D1+D2+D3+D4+D5)=0.432
(786) ρ=0.0062
(787) ν1−ν2=55.98−23.33=32.65
(788) CRA (incident angle of chief ray onto image plane) (angle of view of 31 degrees)=24.9°
(789) |R4/f|=0.629
(790) |R2/R1|=28.4
(791) |R6/f|=0.303
(792) |R4/R3|=0.497
(793) As described below, Condition Formulas (1) to (13) recited above are satisfied in the example. As recited above, it can be seen that the imaging optical system 12 according to the sixth example has good performance.
(794) Seventh Example
(795) FIG. 50 illustrates the configuration of an imaging lens according to a seventh example.
(796) FIG. 51 and FIG. 52 are various aberration diagrams of the imaging lens according to the seventh example.
(797) FIG. 53 illustrates the exit pupil position of the imaging lens according to the seventh example.
(798) FIG. 54 illustrates the configurations and numerical values of the exit pupils of the imaging lens according to the seventh example.
(799) Table 8 recited below shows the curvature radius Ri, the spacing Di, the refractive index nd, and the dispersion value νd for the surfaces of the imaging optical system 12 according to the seventh example.
(800) TABLE-US-00008 TABLE 8 f 4.86 mm F-NUMBER = 2.2 ω = 30.6° SURFACE Ri Di nd νd APERTURE STOP(s) INFINITY 0.00000 1 2.12423 0.93458 1.51990 64.20 2 37.39501 0.16594 3 5.88465 0.50792 1.63790 23.20 4 3.05524 0.83653 5 −5.55943 0.80042 1.54413 55.98 6 −1.48018 0.08598 7 21.83976 0.80006 1.53438 56.20 8 1.55264 1.13420 9 INFINITY 0.15000 1.45844 67.83 (MLA) 10  INFINITY 0.30000
(801) The aspherical surface data of the imaging optical system 12 according to the seventh example is as follows.
(802) First Surface:
(803) K=−2.01072644
(804) a4=0.01838989
(805) a6=−0.01120705
(806) a8=0.00185685
(807) a10=−0.00242617
(808) a12=−0.00046308
(809) a14=−0.00034961
(810) Second Surface:
(811) K=−1305.96793
(812) a4=−0.06279411
(813) a6=−0.01763769
(814) a8=0.01544627
(815) a10=−0.00409325
(816) a12=−0.00059032
(817) Third Surface:
(818) K=3.03239511
(819) a4=−0.06908079
(820) a6=0.01037376
(821) a8=−0.03496048
(822) a10=0.05621924
(823) a12=−0.02629639
(824) a14=0.00412339
(825) Fourth Surface:
(826) K=−0.35011579
(827) a4=0.00205137
(828) a6=0.00550642
(829) a8=−0.00917968
(830) a10=0.00604146
(831) a12=0.00723858
(832) a14=−0.00346392
(833) Fifth Surface:
(834) K=12.18532886
(835) a4=0.06123213
(836) a6=−0.01934789
(837) a8=0.01421314
(838) a10=−0.00576620
(839) a12=0.00031621
(840) a14=0.00023828
(841) Sixth Surface:
(842) K=−5.21074495
(843) a4=−0.02290518
(844) a6=0.01943752
(845) a8=0.00171549
(846) a10=−0.00140683
(847) a12=−0.00002655
(848) a14=0.00002786
(849) Seventh Surface:
(850) K=81.83620738
(851) a4=−0.07469087
(852) a6=0.00777992
(853) a8=0.00416899
(854) a10=−0.00154534
(855) a12=0.00019355
(856) a14=−0.00000648
(857) Eighth Surface:
(858) K=−7.1805299
(859) a4=−0.05132788
(860) a6=0.01330203
(861) a8=−0.00322747
(862) a10=0.00041323
(863) a12=−0.00002165
(864) a14=−0.00000068
(865) f1/f=0.884
(866) |f2|/f=2.205
(867) TL/f=1.177
(868) (R7+R8)/(R7−R8)=1.726
(869) D34/f=0.018
(870) hc(G3R)/(D1+D2+D3+D4+D5)=0.437
(871) ρ=0.002
(872) ν1−ν2=64.2−23.2=41.0
(873) CRA (incident angle of chief ray onto image plane) (angle of view of 31 degrees)=24.5°
(874) |R4/f|=0.629
(875) |R2/R1|=17.604
(876) |R6/f|=0.305
(877) |R4/R3|=0.519
(878) As described below, Condition Formulas (1) to (13) recited above are satisfied in the example. As recited above, it can be seen that the imaging optical system 12 according to the seventh example has good performance.
(879) Eighth Example
(880) FIG. 55 illustrates the configuration of an imaging lens according to an eighth example.
(881) FIG. 56 and FIG. 57 are various aberration diagrams of the imaging lens according to the eighth example.
(882) FIG. 58 illustrates the exit pupil position of the imaging lens according to the eighth example.
(883) FIG. 59 illustrates the configurations and numerical values of the exit pupils of the imaging lens according to the eighth example.
(884) Table 9 recited below shows the curvature radius Ri, the spacing Di, the refractive index nd, and the dispersion value νd for the surfaces of the imaging optical system 12 according to the eighth example.
(885) TABLE-US-00009 TABLE 9 f 4.86 mm F-NUMBER = 2.2 ω = 30.6° SURFACE Ri Di nd νd APERTURE STOP(s) INFINITY 0.00000 1 2.12245 0.93396 1.51990 64.20 2 36.06678 0.16854 3 5.79982 0.52564 1.65055 21.53 4 3.04856 0.82517 5 −5.56787 0.80000 1.54413 55.98 6 −1.48105 0.09316 7 23.66683 0.80000 1.53438 56.20 8 1.55398 1.1342 9 INFINITY 0.15000 1.45844 67.83 (MLA) 10  INFINITY 0.30000
(886) The aspherical surface data of the imaging optical system 12 according to the eighth example is as follows.
(887) First Surface:
(888) K=−2.01449298
(889) a4=0.01843795
(890) a6=−0.01105796
(891) a8=0.00186031
(892) a10=−0.00245144
(893) a12=−0.00046593
(894) a14=−0.00034403
(895) Second Surface:
(896) K=−1147.538435
(897) a4=−0.06283036
(898) a6=−0.01765873
(899) a8=0.01550469
(900) a10=−0.00405598
(901) a12=−0.00060426
(902) Third Surface:
(903) K=3.14844805
(904) a4=−0.06897041
(905) a6=0.01039228
(906) a8=−0.03498819
(907) a10=0.05620625
(908) a12=−0.02628939
(909) a14=0.00412580
(910) Fourth Surface:
(911) K=−0.44070840
(912) a4=0.00157574
(913) a6=0.00543905
(914) a8=−0.00910431
(915) a10=0.00611069
(916) a12=0.00728020
(917) a14=−0.00344276
(918) Fifth Surface:
(919) K=12.09442763
(920) a4=0.06095991
(921) a6=−0.01939214
(922) a8=0.01420609
(923) a10=−0.00576103
(924) a12=0.00030948
(925) a14=0.00023678
(926) Sixth Surface:
(927) K=−5.15217881
(928) a4=−0.02285392
(929) a6=0.01946222
(930) a8=0.00171757
(931) a10=−0.00140762
(932) a12=−0.00002669
(933) a14=0.00002854
(934) Seventh Surface:
(935) K=89.41103384
(936) a4=−0.07507780
(937) a6=0.00774836
(938) a8=0.00418726
(939) a10=−0.00154118
(940) a12=0.00019432
(941) a14=−0.00000641
(942) Eighth Surface:
(943) K=−7.14609635
(944) a4=−0.05186921
(945) a6=0.01331282
(946) a8=−0.00322927
(947) a10=0.00041286
(948) a12=−0.00002153
(949) a14=−0.00000069
(950) f1/f=0.885
(951) |f2|/f=2.20
(952) TL/f=1.176
(953) (R7+R8)/(R7−R8)=1.725
(954) D34/f=0.019
(955) hc(G3R)/(D1+D2+D3+D4+D5)=0.436
(956) ρ=0.0198
(957) ν1−ν2=64.2−21.53=42.67
(958) CRA (incident angle of chief ray onto image plane) (angle of view of 31 degrees)=24.4°
(959) |R4/f|=0.628
(960) |R2/R1|=16.993
(961) |R6/f|=0.305
(962) |R4/R3|=0.526
(963) As described below, Condition Formulas (1) to (13) recited above are satisfied in the example. As recited above, it can be seen that the imaging optical system 12 according to the eighth example has good performance.
(964) Ninth Example
(965) FIG. 60 illustrates the configuration of an imaging lens according to a ninth example.
(966) FIG. 61 and FIG. 62 are various aberration diagrams of the imaging lens according to the ninth example.
(967) FIG. 63 illustrates the exit pupil position of the imaging lens according to the ninth example.
(968) FIG. 64 illustrates the configurations and numerical values of the exit pupils of the imaging lens according to the ninth example.
(969) Table 10 recited below shows the curvature radius Ri, the spacing Di, the refractive index nd, and the dispersion value νd for the surfaces of the imaging optical system 12 according to the ninth example.
(970) TABLE-US-00010 TABLE 10 f 4.69 mm F-NUMBER = 2.2 ω = 31.4° SURFACE Ri Di nd νd APERTURE STOP(s) INFINITY 0.00000 1 2.12938 1.01962 1.54413 55.98 2 55.48939 0.13984 3 5.68597 0.4059 1.61422 25.58 4 2.98291 0.77601 5 −5.27774 0.74673 1.54413 55.98 6 −1.41245 0.04581 7 47.51532 0.74698 1.53438 56.20 8 1.53048 0.30000 9 INFINITY 0.78000 1.51680 64.16 (CG) 10  INFINITY 0.33883 11  INFINITY 0.15000 1.45844 67.83 (MLA) 12  INFINITY 0.30000
(971) The aspherical surface data of the imaging optical system 12 according to the ninth example is as follows.
(972) First Surface:
(973) K=−2.07979281
(974) a4=0.02094394
(975) a6=−0.00584305
(976) a8=0.0128969
(977) a10=−0.00343039
(978) a12=0.00007679
(979) Second Surface:
(980) K=0.000
(981) a4=−0.04801788
(982) a6=−0.02226239
(983) a8=0.02187110
(984) a10=−0.00683319
(985) a12=−0.00000771
(986) Third Surface:
(987) K=3.3647356
(988) a4=−0.07035952
(989) a6=0.01835518
(990) a8=−0.04842281
(991) a10=0.07717032
(992) a12=−0.03752560
(993) a14=0.00602166
(994) Fourth Surface:
(995) K=−0.01144097
(996) a4=−0.01511522
(997) a6=0.01382556
(998) a8=−0.00948128
(999) a10=0.00363352
(1000) a12=0.00911895
(1001) a14=−0.00304805
(1002) Fifth Surface:
(1003) K=12.89250473
(1004) a4=0.04518569
(1005) a6=−0.0319430
(1006) a8=0.01874454
(1007) a10=−0.00610893
(1008) a12=0.00015106
(1009) a14=0.00007946
(1010) Sixth Surface:
(1011) K=−5.50850265
(1012) a4=−0.06312643
(1013) a6=0.02019360
(1014) a8=0.00531823
(1015) a10=−0.00159110
(1016) a12=−0.00000414
(1017) a14=−0.00000252
(1018) Seventh Surface:
(1019) K=0.00000
(1020) a4=−0.11383384
(1021) a6=0.01446762
(1022) a8=0.00712047
(1023) a10=−0.00183171
(1024) a12=0.00011129
(1025) Eighth Surface:
(1026) K=−7.81669316
(1027) a4=−0.06252056
(1028) a6=0.01564798
(1029) a8=−0.00396550
(1030) a10=0.00057440
(1031) a12=−0.00003921
(1032) f1/f=0.86
(1033) |f2|/f=2.307
(1034) TL/f=1.224
(1035) (R7+R8)/(R7−R8)=1.731
(1036) D34/f=0.0098
(1037) hc(G3R)/(D1+D2+D3+D4+D5)=0.431
(1038) ρ=0.106
(1039) ν1−ν2=55.98−25.58=30.4
(1040) CRA (incident angle of chief ray onto image plane) (angle of view of 31 degrees)=26.4°
(1041) |R4/f|=0.635
(1042) |R2/R1|=26.06
(1043) |R6/f|=0.301
(1044) |R4/R3|=0.525
(1045) As described below, Condition Formulas (1) to (13) recited above are satisfied in the example. As recited above, it can be seen that the imaging optical system 12 according to the ninth example has good performance.
(1046) Tables 11 and 12 show the values of the condition formulas of the examples.
(1047) TABLE-US-00011 TABLE 11 FIFTH FIRST EXAMPLE SECOND EXAMPLE THIRD EXAMPLE FOURTH EXAMPLE EXAMPLE CONDITION FORMULA (1) 0.880 0.871 0.875 0.870 0.871 CONDITION FORMULA (2) 2.227 2.090 2.720 2.390 2.27 CONDITION FORMULA (3) 1.177 1.190 1.170 1.170 1.170 CONDITION FORMULA (4) 1.726 1.876 1.952 1.826 1.773 CONDITION FORMULA (5) 0.014 0.026 0.037 0.022 0.017 CONDITION FORMULA (6) 0.427 0.442 0.436 0.433 0.432 CONDITION FORMULA (7) 0.069 0.007 0.058 0.06 0.04 CONDITION FORMULA (8) 40.70 36.13 36.13 42.60 42.60 CONDITION FORMULA (9) 26.0° 22.6° 23.9° 24.2° 24.1° CONDITION FORMULA(10) 0.624 0.621 0.680 0.632 0.620 CONDITION FORMULA (11) 16.682 16.740 20.670 18.975 18.704 CONDITION FORMULA (12) 0.302 0.344 0.363 0.329 0.314 CONDITION FORMULA (13) 0.524 0.495 0.572 0.546 0.53
(1048) TABLE-US-00012 TABLE 12 SIXTH EXAMPLE SEVENTH EXAMPLE EIGHTH EXAMPLE NINTH EXAMPLE CONDITION FORMULA (1) 0.852 0.884 0.885 0.860 CONDITION FORMULA (2) 2.099 2.205 2.200 2.307 CONDITION FORMULA (3) 1.180 1.177 1.176 1.224 CONDITION FORMULA (4) 1.727 1.726 1.73 1.731 CONDITION FORMULA (5) 0.013 0.018 0.019 0.010 CONDITION FORMULA (6) 0.432 0.437 0.436 0.431 CONDITION FORMULA (7) 0.062 0.002 0.020 0.11 CONDITION FORMULA (8) 32.65 41.00 42.67 30.40 CONDITION FORMULA (9) 24.9° 24.5° 24.4° 26.4° CONDITION FORMULA (10) 0.629 0.629 0.628 0.635 CONDITION FORMULA (11) 28.40 17.60 16.99 26.06 CONDITION FORMULA (12) 0.303 0.305 0.305 0.301 CONDITION FORMULA (13) 0.497 0.519 0.526 0.525
(1049) As shown in Tables 11 and 12, each of Condition Formulas (1) to (13) recited above are satisfied in the first to ninth examples.
(1050) According to the imaging lens and the solid state imaging device according to the embodiment as described above, both a high-precision range image and a good visible image can be acquired.
(1051) Although an embodiment and examples are described hereinabove, the invention is not limited to these examples. For example, although the embodiment and examples recited above illustrate examples in which the cover glass (CG) and the microlens array (MLA) are provided, a configuration that includes only the microlens array (MLA) may be used. Also, the values illustrated in the examples recited above are merely examples; and other values may be used as long as the conditions of the invention are satisfied. Further, additions, deletions, or design modifications of the components or appropriate combinations of the features of the embodiments appropriately made by one skilled in the art in regard to the embodiments and the examples described above are within the scope of the invention to the extent that the spirit of the invention is included.
(1052) While certain embodiments have been described, these embodiments have been presented by way of example only, and are not intended to limit the scope of the inventions. Indeed, the novel embodiments described herein may be embodied in a variety of other forms; furthermore, various omissions, substitutions and changes in the form of the embodiments described herein may be made without departing from the spirit of the inventions. The accompanying claims and their equivalents are intended to cover such forms or modifications as would fall within the scope and spirit of the invention.

## Claims

1. An imaging lens, comprising: a first optical system including an optical axis; and a microlens array provided between the first optical system and an imaging element, the microlens array including a plurality of microlens units provided in a first plane, the imaging element including a plurality of pixel groups, each of the pixel groups including a plurality of pixels, the microlens units respectively overlapping the pixel groups when projected onto the first plane, the first optical system including: an aperture stop; a first lens provided between the aperture stop and the microlens array, the first lens having a first surface, a second surface, and a positive refractive power, the first surface opposing the aperture stop, the second surface being provided between the first surface and the microlens array; a second lens provided between the first lens and the microlens array, the second lens having a third surface, a fourth surface, and a negative refractive power, the third surface opposing the second surface, the fourth surface being provided between the third surface and the microlens array; a third lens provided between the second lens and the microlens array, the third lens having a fifth surface, a sixth surface, and a positive refractive power, the fifth surface opposing the fourth surface, the sixth surface being provided between the fifth surface and the microlens array; and a fourth lens provided between the third lens and the microlens array, the fourth lens having a seventh surface, an eighth surface, and a negative refractive power, the seventh surface opposing the sixth surface, the eighth surface being provided between the seventh surface and the microlens array,  a curvature radius of the first surface being positive, each of a curvature radius of the third surface and a curvature radius of the fourth surface being positive, each of a curvature radius of the fifth surface and a curvature radius of the sixth surface being negative, each of a curvature radius of the seventh surface and a curvature radius of the eighth surface being positive, at least one selected from the first to eighth surfaces having an aspherical configuration, Formulas (1) to (5) being satisfied, where f is a focal length of the first optical system, f1 is a focal length of the first lens, f2 is a focal length of the second lens, f3 is a focal length of the third lens, TL is a distance between the aperture stop and the imaging element, R7 is a curvature radius of the seventh surface, R8 is a curvature radius of the eighth surface, and D34 is an air spacing distance along the optical axis between the third lens and the fourth lens:
 0.85≦f1/f<1.0  (1)
 1.5<|f2|/f<3.0  (2)
 TL/f<1.3  (3)
 1<(R7+R8)/(R7−R8)<5  (4)
 0<D34/f<0.05  (5).
 2. The lens according to claim 1, wherein the microlens array demagnifies an image formed by the first optical system, and a demagnification ratio of the image due to the microlens array is not less than 0.001 and not more than 0.87.
 3. The lens according to claim 1, wherein Formula (6) is satisfied, where a distance between the optical axis and a position where a chief ray of off-axis light rays intersects the sixth surface is hc(G3R), the off-axis light rays intersecting the optical axis, a distance along the optical axis between the aperture stop and the sixth surface is D1+D2+D3+D4+D5, D1 is a thickness along the optical axis of the first lens, D2 is a product of a first distance and a first refractive index, the first distance being a distance along the optical axis between the first lens and the second lens, the first refractive index being an index of a region between the first lens and the second lens, D3 is a thickness along the optical axis of the second lens, D4 is a product of a second distance and a second refractive index, the second distance being a distance along the optical axis between the second lens and the third lens, the second refractive index being an index of a region between the second lens and the third lens, and D5 is a thickness along the optical axis of the third lens:
 0.3<hc(G3R)/(D1+D2+D3+D4+D5)<0.5  (6).
 4. The lens according to claim 1, wherein the first lens includes at least one selected from glass and a resin, and each of the second lens, the third lens, and the fourth lens includes a resin.
 5. The lens according to claim 1, wherein a configuration of off-axis light rays at an exit pupil plane of the first optical system has a first diameter and a second diameter when the configuration is treated as an ellipse, the off-axis light rays intersecting the optical axis, the first diameter being along a first direction in the exit pupil plane, the second diameter being along a second direction orthogonal to the first direction and in the exit pupil plane, Formula (7) is satisfied, where a is ½ times the first diameter, b is ½ times the second diameter, ρ is flattening, a=hx(EXTPURX), b=(hy(EXTPiUR)−hy(EXTPiDW))/2, and ρ=|1−b/a|,  the off-axis light rays include: an upper light ray; a lower light ray positioned between the upper light ray and the optical axis at the exit pupil plane; and a chief ray positioned between the upper light ray and the lower light ray at the exit pupil plane,  hy(EXTPiUR) is a distance along the second direction between the optical axis and a position where the upper light ray passes through the exit pupil plane, hy(EXTPiDW) is a distance along the second direction between the optical axis and a position where the lower light ray passes through the exit pupil plane, and hx(EXTPURX) is ½ times a length along the first direction of the off-axis light rays at the exit pupil plane:
 0≦ρ<0.3  (7).
 6. The lens according to claim 1, wherein Formula (8) is satisfied, where ν1 is an Abbe number of the first lens, and ν2 is an Abbe number of the second lens:
 0<ν1−ν2  (8).
 7. The lens according to claim 1, wherein Formula (9) is satisfied, where αi is an incident angle of a chief ray on a surface where the pixels are provided, and the chief ray is a chief ray of off-axis light rays at a maximum angle of view, the off-axis light rays traveling in a direction intersecting the optical axis:
 0°≦αi≦30°  (9).
 8. The lens according to claim 1, further comprising an optical filter provided between the first optical system and the microlens array.
 9. The lens according to claim 1, wherein the imaging element is provided between the first optical system and a virtual imaging point of the first optical system.
 10. A solid state imaging device, comprising: the imaging lens according to claim 1; and a solid-state imaging element to convert light passing through the imaging lens into an electrical signal.
 11. The device according to claim 10, wherein the solid-state imaging element outputs a plenoptic image.
 12. The device according to claim 11, wherein the plenoptic image includes a plurality of picture cells, each of the picture cells corresponds to one selected from a plurality of colors, the colors being different from each other, and the device adjusts a signal balance between the colors of the plenoptic image.
 13. The device according to claim 11, wherein the plenoptic image includes a plurality of picture cells including a first picture cell corresponding to a signal of a first color, and the device estimates a signal of a second color of the first picture cell by referring to a picture element disposed around the first picture cell, the second color being different from the first color.
 14. The device according to claim 11, wherein the plenoptic image includes a plurality of image points corresponding to a first point on a subject, and the device calculates a correspondence between the first point and each of the image points.
 15. The device according to claim 14, wherein the device calculates a two-dimensional image by synthesizing a picture cell value of each of the image points based on the correspondence and calculating a post-synthesis signal corresponding to the first point.
