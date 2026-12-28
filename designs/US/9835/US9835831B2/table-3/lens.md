# Wide-angle lens, 7 elements, 7.016 mm, f/1.4

- lens: US9835831B2/table-3
- source: US9835831B2
- example: Table 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.016
- f_number: 1.4
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 7.016 mm at
f/1.4, with a half field of 47.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.5006 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.30999265 | 6.69 | 1.65 / 21.4 | element 1, asphere |
| 2 | 89.51805989 | 2.123 | air | asphere |
| 3 | 265.9237017 | 3.507 | 1.55 / 56.5 | element 2, asphere |
| 4 | 5.817261412 | 18.739 | air | asphere |
| 5 | infinity | -0.307 | air | stop |
| 6 | 26.13658896 | 2.057 | 1.565 / 58 | element 3, asphere |
| 7 | -21.98589916 | 0.945 | air | asphere |
| 8 | 17.96887411 | 5.893 | 1.565 / 58 | element 4, asphere |
| 9 | -20.55243477 | 1.029 | air | asphere |
| 10 | -18.88228376 | 1.448 | 1.632 / 23.4 | element 5, asphere |
| 11 | 10.83179833 | 1.595 | air | asphere |
| 12 | 10.31720295 | 3.747 | 1.565 / 58 | element 6, asphere |
| 13 | -38.56121899 | 4.786 | air | asphere |
| 14 | 11.26133857 | 6.137 | 1.565 / 58 | element 7, asphere |
| 15 | 14.18372014 | 0.8 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.61 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.3345583 | 1.747694E-06 | -5.93348E-09 | -1.796E-11 | 1E-14 |
| 2 | 21.21547 | 1.511633E-06 | -9.42374E-09 | -6.599E-11 | -1E-14 |
| 3 | -7.965458 | 4.224255E-06 | -5.125456E-08 | -8.886E-11 | 4.7E-13 |
| 4 | -0.6166041 | 4.978518E-05 | -5.834523E-07 | -9.17941E-09 | -3.6177E-10 |
| 6 | 8.354258 | -1.085617E-04 | -6.301166E-07 | -1.434333E-08 | -4.9218E-10 |
| 7 | 1.087213 | -4.608874E-05 | 1.153742E-06 | -3.424057E-08 | -3.117E-11 |
| 8 | -5.968652 | 5.219771E-05 | -9.195493E-07 | -1.447981E-08 | 2.114E-11 |
| 9 | -45.21029 | -3.911505E-04 | -3.278629E-06 | 7.548049E-08 | -4.0677E-10 |
| 10 | -2.570506 | -1.441251E-04 | -2.643422E-06 | 2.104616E-08 | 6.022E-10 |
| 11 | -15.06173 | 4.381816E-05 | 6.365011E-06 | -1.895473E-07 | 1.61075E-09 |
| 12 | -8.958277 | -1.032315E-04 | -8.750348E-07 | 1.276907E-08 | -1.3399E-09 |
| 13 | 13.36178 | -2.563268E-04 | 3.153044E-06 | -4.297162E-08 | -3.6344E-10 |
| 14 | -4.018327 | -1.525988E-04 | -2.789229E-06 | -3.954829E-08 | -2.6067E-10 |
| 15 | -7.068737 | -7.18158E-04 | -1.462955E-06 | 6.996885E-08 | -4.2987E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.0156 | mm | 0.0281 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 97.151 | mm | 0.777 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.831 | mm | 0.0866 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 21.399 | mm | 0.171 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 17.906 | mm | 0.143 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.607 | mm | 0.0849 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 14.771 | mm | 0.118 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 54.802 | mm | 0.438 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element1` (calculated 97.9887): printed focal length is at the 555 nm
  reference wavelength, the indices are d-line values.
