# Wide-angle lens, 7 elements, 6.404 mm, f/1.4

- lens: US11493737B2/embodiment-5
- source: US11493737B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.404
- f_number: 1.4
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 6.404 mm at
f/1.4, with a half field of 50 degrees.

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
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.542109497 | 0.462 | 2.001 / 29.13 | element 1, asphere |
| 2 | -357.0900649 | 0.145 | air | asphere |
| 3 | infinity | -0.095 | air | stop |
| 4 | -47.91258137 | 0.2 | 1.607 / 26.6 | element 2, asphere |
| 5 | 5.98006608 | 0.662 | air | asphere |
| 6 | 24.18118235 | 1.455 | 1.565 / 58 | element 3, asphere |
| 7 | -18.53493788 | 0.186 | air | asphere |
| 8 | 22.08973305 | 0.442 | 1.514 / 56.8 | element 4, asphere |
| 9 | -7.234059452 | 0.05 | air | asphere |
| 10 | -19.51688283 | 0.446 | 1.661 / 20.4 | element 5, asphere |
| 11 | 22.56127517 | 0.684 | air | asphere |
| 12 | -3.404690424 | 2.352 | 1.565 / 54.5 | element 6, asphere |
| 13 | -2.50388046 | 0.05 | air | asphere |
| 14 | 4.47930309 | 1.673 | 1.661 / 20.4 | element 7, asphere |
| 15 | 2.647093769 | 1.5 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.802 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.798824E-03 | -5.632021E-04 | -1.188733E-04 | 1.596807E-05 |
| 2 | -50 | 1.409753E-03 | 5.106194E-04 | -3.050568E-04 | 2.627584E-05 |
| 4 | 29.34883 | 1.241225E-02 | -3.086597E-04 | 1.001208E-04 | -1.695453E-05 |
| 5 | 0.1270147 | 5.231216E-03 | -2.131715E-03 | 4.156287E-04 | -3.036834E-05 |
| 6 | -0.9531827 | -1.874173E-03 | -2.137339E-06 | -3.055664E-05 | -8.17612E-07 |
| 7 | -5.484336 | -1.748505E-02 | 1.044623E-03 | -1.908065E-05 | -6.238776E-06 |
| 8 | 21.6772 | -1.714669E-02 | -4.79356E-04 | 2.664167E-06 | 3.461532E-06 |
| 9 | -21.81745 | -4.008342E-03 | -8.33565E-04 | 8.489338E-05 | -1.04481E-05 |
| 10 | 40.848 | -9.23124E-03 | -1.477547E-05 | 7.042535E-05 | -9.966524E-06 |
| 11 | -16.69264 | -7.552707E-03 | 1.332538E-04 | 1.610644E-05 | -7.754682E-07 |
| 12 | -4.379206 | -1.355888E-03 | 1.149945E-05 | 2.373483E-05 | -7.301227E-07 |
| 13 | -2.686311 | -6.8626E-03 | 3.513671E-04 | -2.422492E-05 | 1.301749E-06 |
| 14 | -0.3403668 | -7.813012E-03 | 1.567588E-04 | -2.685606E-06 | -5.830335E-08 |
| 15 | -4.029276 | -2.376038E-03 | 6.106226E-05 | -1.023616E-06 | 3.220507E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.4044 | mm | 0.0256 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.383 | mm | 0.0511 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.688 | mm | 0.0695 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 18.743 | mm | 0.15 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.623 | mm | 0.085 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.627 | mm | 0.125 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.585 | mm | 0.0687 | printed | TABLE-US-00019 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -15.291 | mm | 0.122 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -15.7648): printed -15.627 vs -15.765 from the data;
  matches n about 1.667 instead of the printed 1.661.
