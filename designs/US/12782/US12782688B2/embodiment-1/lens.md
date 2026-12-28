# Wide-angle lens, 9 elements, 6.41 mm, f/1.65

- lens: US12782688B2/embodiment-1
- source: US12782688B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.41
- f_number: 1.65
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN INDUSTRIAL OPTICS CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 9 elements and 8 aspheric surfaces.
The focal length is 6.41 mm at f/1.65, with a half field of 50 degrees.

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
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -134.2375 | 0.95 | 1.5 / 66.1 | element 1 |
| 2 | 5.1205 | 2.146 | air |  |
| 3 | -23.3097 | 1.427 | 1.66 / 20.4 | element 2, asphere |
| 4 | -38.8278 | 0.7 | air | asphere |
| 5 | infinity | 1.258 | air | stop |
| 6 | -35.441 | 1.315 | 1.805 / 25.5 | element 3 |
| 7 | -58.0384 | 0.352 | air |  |
| 8 | 151.9651 | 2.031 | 1.788 / 47.5 | element 4 |
| 9 | -9.434 | -1.24 | air |  |
| 10 | infinity | 3.309 | air |  |
| 11 | 94.7071 | 3.87 | 1.678 / 55.5 | element 5 |
| 12 | -14.6382 | 0.537 | air |  |
| 13 | 22.4716 | 4.624 | 1.544 / 56 | element 6, asphere |
| 14 | -7.0236 | 0.03 | 1.485 / 53.2 | element 7, asphere |
| 15 | -7.0236 | 0.901 | 1.697 / 16.3 | element 8, asphere |
| 16 | -166.2464 | 2.146 | air | asphere |
| 17 | 11.5068 | 2.266 | 1.697 / 16.3 | element 9, asphere |
| 18 | 9.8199 | 1 | air | asphere |
| 19 | infinity | 0.9 | 1.517 / 64.2 |  |
| 20 | infinity | 1.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 42.1166 | 9.448E-05 | 2.928E-04 | -9.395E-05 | 1.729E-05 | -1.716E-06 | 8.544E-08 | -1.551E-09 |
| 4 | -90 | -7.034E-05 | 4.801E-04 | -1.652E-04 | 3.06E-05 | -2.998E-06 | 1.388E-07 | -2.13E-09 |
| 13 | 12.3135 | -1.772E-04 | 1.012E-05 | -8.469E-07 | 2.672E-08 | -4.099E-10 | 0 | 0 |
| 14 | 0.423818 | 2.381E-03 | -2.669E-04 | 1.964E-05 | -7.136E-07 | 1.313E-08 | -9.194E-11 | 0 |
| 15 | 0.423818 | 2.381E-03 | -2.669E-04 | 1.964E-05 | -7.136E-07 | 1.313E-08 | -9.194E-11 | 0 |
| 16 | -90 | -6.194E-04 | 5.907E-06 | 1.987E-07 | 2.791E-08 | -1.635E-09 | 1.972E-11 | 0 |
| 17 | -24.3097 | -1.641E-03 | -3.674E-05 | 1.198E-06 | 7.413E-08 | -1.498E-09 | -5.52E-11 | 7.364E-13 |
| 18 | -19.101 | -1.052E-03 | -3.874E-05 | 2.776E-06 | -2.544E-08 | -1.833E-09 | 7.696E-11 | -1.214E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.41 | mm | 0.0256 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.83 | mm | 0.0786 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -91.73 | mm | 0.734 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -116.06 | mm | 0.928 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.34 | mm | 0.0907 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 18.97 | mm | 0.152 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.41 | mm | 0.0833 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -10.54 | mm | 0.0843 | printed | TABLE-US-00001 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -214.37 | mm | 1.71 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
