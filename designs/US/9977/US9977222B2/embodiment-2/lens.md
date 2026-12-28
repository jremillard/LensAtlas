# Miniature camera lens, 6 elements, 4.02 mm, f/2.3

- lens: US9977222B2/embodiment-2
- source: US9977222B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.02
- f_number: 2.3
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.02 mm at f/2.3, with a half field of 38.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.465 | 0.526 | 1.545 / 56.1 | element 1, asphere |
| 2 | 15.483 | -0.009 | air | asphere |
| 3 | infinity | 0.059 | air | stop |
| 4 | 6.457 | 0.23 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.515 | 0.344 | air | asphere |
| 6 | 19.084 | 0.371 | 1.545 / 56.1 | element 3, asphere |
| 7 | -16.706 | 0.177 | air | asphere |
| 8 | -2.876 | 0.413 | 1.639 / 23.5 | element 4, asphere |
| 9 | -3.876 | 0.203 | air | asphere |
| 10 | 2.796 | 0.406 | 1.545 / 56.1 | element 5, asphere |
| 11 | 2.555 | 0.289 | air | asphere |
| 12 | 2.11 | 0.664 | 1.545 / 56.1 | element 6, asphere |
| 13 | 1.555 | 0.5 | air | asphere |
| 14 | infinity | 0.175 | 1.517 / 64.2 |  |
| 15 | infinity | 0.348 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.23473 | 6.572E-03 | -2.0886E-03 | 4.8999E-02 | -2.0754E-01 | 2.7555E-01 | -1.7444E-01 | 0 |
| 2 | -56.679 | -2.1104E-01 | 6.9743E-01 | -1.4354E+00 | 1.6786E+00 | -1.0926E+00 | 2.6428E-01 | 0 |
| 4 | -28.826 | -2.908E-01 | 1.0948E+00 | -2.4033E+00 | 3.5034E+00 | -2.8733E+00 | 1.0114E+00 | 0 |
| 5 | 0.3328 | -1.5011E-01 | 5.4164E-01 | -1.09E+00 | 1.6296E+00 | -1.2252E+00 | 4.4076E-01 | 0 |
| 6 | -89.109 | -1.4334E-01 | -8.2206E-02 | 2.9417E-01 | -8.7703E-01 | 1.2399E+00 | -5.0438E-01 | 0 |
| 7 | -61.09 | -1.7607E-01 | 3.3854E-02 | -1.7062E-01 | 2.0439E-01 | 1.9365E-01 | -2.4087E-01 | 4.6813E-02 |
| 8 | 6.1434 | -1.1649E-01 | 3.4257E-01 | -9.0874E-01 | 1.6622E+00 | -1.3035E+00 | 3.751E-01 | 0 |
| 9 | -7.0231 | -1.3673E-01 | 1.4499E-01 | -1.8456E-01 | 2.9055E-01 | -2.1462E-01 | 6.9863E-02 | -8.3673E-03 |
| 10 | -1.6502 | -4.8836E-02 | -8.3355E-02 | 6.5141E-02 | -4.2164E-02 | 2.109E-02 | -5.8257E-03 | 6.5048E-04 |
| 11 | -25.606 | 8.0931E-02 | -1.1345E-01 | 5.7874E-02 | -1.9288E-02 | 4.1481E-03 | -5.2363E-04 | 2.9082E-05 |
| 12 | -1.9421 | -3.3828E-01 | 2.2923E-01 | -1.0779E-01 | 3.2041E-02 | -5.5292E-03 | 5.0742E-04 | -1.9242E-05 |
| 13 | -0.94835 | -2.7766E-01 | 1.5001E-01 | -6.4079E-02 | 1.7405E-02 | -2.8098E-03 | 2.4666E-04 | -9.0253E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.02 | mm | 0.0161 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.93 | mm | 0.0234 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.6 | mm | 0.0528 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.41 | mm | 0.131 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -20.8 | mm | 0.166 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -133.96 | mm | 1.07 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -18.81 | mm | 0.15 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
