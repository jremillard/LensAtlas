# Telephoto lens, 6 elements, 26.67 mm, f/3.3

- lens: US11391928B2/embodiment-6
- source: US11391928B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: telephoto lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.67
- f_number: 3.3
- half_field_deg: 11.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 26.67 mm at f/3.3, with a half field of 11.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.694 | 2.352 | 1.571 / 53 | element 1, asphere |
| 2 | -28.423 | 0.12 | air | asphere |
| 3 | -110.014 | 1.174 | 1.7 / 16.5 | element 2, asphere |
| 4 | 26.622 | 0.08 | air | asphere |
| 5 | 26.992 | 1.003 | 1.566 / 37.4 | element 3, asphere |
| 6 | 82.5 | 0.981 | air | asphere |
| 7 | -6.802 | 0.38 | 1.544 / 56 | element 4, asphere |
| 8 | 53.961 | 0.201 | air | asphere |
| 9 | -7.798 | 0.672 | 1.686 / 18.4 | element 5, asphere |
| 10 | -8.022 | -0.06 | air | asphere |
| 11 | infinity | 0.15 | air | stop |
| 12 | 4.406 | 0.798 | 1.544 / 56 | element 6, asphere |
| 13 | 5.521 | 12 | air | asphere |
| 14 | infinity | 0.452 | 1.517 / 64.2 |  |
| 15 | infinity | 4.763 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.48705 | 4.57E-05 | -3.3789E-05 | 2.8379E-06 | -1.4803E-07 | 4.5757E-09 | -4.1047E-11 | 0 |
| 2 | -2.5228 | -5.6468E-04 | 1.8285E-04 | -1.7788E-05 | 9.2311E-07 | -2.301E-08 | 2.1301E-10 | 0 |
| 3 | -90 | -1.0713E-03 | 4.3033E-04 | -4.9825E-05 | 2.9502E-06 | -8.8157E-08 | 1.0358E-09 | 0 |
| 4 | 18.907 | -2.0082E-03 | 9.8238E-04 | -1.2502E-04 | 6.9518E-06 | 3.4366E-09 | -1.67E-08 | 5.043E-10 |
| 5 | -90 | -1.5644E-04 | 7.6543E-04 | -1.0682E-04 | 8.0483E-06 | -2.411E-07 | -1.5698E-09 | 1.0051E-10 |
| 6 | 50 | 6.4257E-04 | -1.1462E-05 | 1.2331E-06 | -1.5543E-08 | -1.2198E-08 | -2.1561E-10 | 0 |
| 7 | -2.8173 | 1.2373E-03 | -2.6036E-05 | -1.2333E-06 | 1.3983E-07 | 1.0969E-08 | -8.737E-10 | 0 |
| 8 | -90 | 6.3735E-04 | 9.7741E-05 | -2.6752E-05 | 3.5171E-06 | -3.5876E-07 | 2.131E-08 | -5.8913E-10 |
| 9 | -54.291 | -1.1528E-03 | 2.9425E-03 | -7.0461E-04 | 9.6967E-05 | -8.0108E-06 | 3.6525E-07 | -6.7758E-09 |
| 10 | -46.985 | -5.7162E-03 | 4.1126E-03 | -9.4432E-04 | 1.2639E-04 | -9.8129E-06 | 3.9332E-07 | -5.2114E-09 |
| 12 | -7.0818 | -1.9346E-03 | 1.3201E-03 | -4.8634E-04 | 7.8805E-05 | -7.8585E-06 | 4.4669E-07 | -1.0892E-08 |
| 13 | -5.5793 | -1.1706E-04 | -2.3689E-04 | 8.1607E-05 | -2.7504E-05 | 3.8389E-06 | -2.4988E-07 | 6.4297E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.67 | mm | 0.107 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.85 | mm | 0.0868 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -30.51 | mm | 0.244 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 70.41 | mm | 0.563 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.09 | mm | 0.0887 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1856.73 | mm | 14.9 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 32.05 | mm | 0.256 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 11.2 deg | 5.42 | mm | 0.108 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
