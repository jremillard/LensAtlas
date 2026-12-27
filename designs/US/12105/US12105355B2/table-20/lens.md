# Camera lens, 9 elements, 5.3 mm, f/3

- lens: US12105355B2/table-20
- source: US12105355B2
- example: Table 20, TABLE-US-00020 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.3
- f_number: 3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sintai Optical (Shenzhen) Co., Ltd. from the patent "Wide-angle lens assembly". It
has 9 elements and 6 aspheric surfaces. The focal length is 5.3 mm at f/3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.13 | 0.8 | 1.91 / 35.25 | element 1 |
| 2 | 6.81 | 1.8 | air |  |
| 3 | 9.08 | 0.7 | 1.88 / 40.77 | element 2 |
| 4 | 5.4 | 4.96 | air |  |
| 5 | -7.78 | 3.11 | 1.52 / 64.05 | element 3, asphere |
| 6 | -6.31 | 0.1 | air | asphere |
| 7 | 6.67 | 2.11 | 1.71 / 29.67 | element 4, asphere |
| 8 | 10.14 | 3 | air | asphere |
| 9 | infinity | 0.1 | air | stop |
| 10 | 13.09 | 1.41 | 1.5 / 81.61 | element 5 |
| 11 | -9.24 | 0.5 | air |  |
| 12 | 19.36 | 2.28 | 1.5 / 81.61 | element 6 |
| 13 | -5.01 | 0.6 | 1.85 / 23.78 | element 7 |
| 14 | -23.86 | 0.61 | air |  |
| 15 | -6.65 | 1.12 | 1.81 / 40.25 | element 8, asphere |
| 16 | -5.25 | 0.93 | air | asphere |
| 17 | -5.47 | 0.8 | 1.85 / 23.78 | element 9 |
| 18 | -9.02 | 2 | air |  |
| 19 | infinity | 0.3 | 1.52 / 64.17 |  |
| 20 | infinity | 2.08 | air |  |
| 21 | infinity | 0.5 | 1.52 / 64.17 |  |
| 22 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 1.078 | 7.67E-04 | -5.67E-05 | 1.85E-06 |
| 6 | 0 | 1.64E-04 | 7.15E-06 | 2.14E-07 |
| 7 | 0 | -7.08E-04 | -6.32E-07 | 3.05E-06 |
| 8 | 0 | -5.78E-04 | -1.26E-05 | 8.43E-06 |
| 15 | 0 | 2.31E-04 | 1.31E-04 | 1.85E-07 |
| 16 | 0 | 8.07E-04 | 6.72E-05 | 3.66E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.3 | mm | 0.051 | printed | TABLE-US-00020 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.3 | mm | 0.0904 | printed | TABLE-US-00020 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.5 | mm | 0.132 | printed | TABLE-US-00020 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 37.3 | mm | 0.298 | printed | TABLE-US-00020 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 21.6 | mm | 0.173 | printed | TABLE-US-00020 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 11.1 | mm | 0.0888 | printed | TABLE-US-00020 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.2 | mm | 0.0656 | printed | TABLE-US-00020 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -7.6 | mm | 0.0608 | printed | TABLE-US-00020 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 22.8 | mm | 0.182 | printed | TABLE-US-00020 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -18.2 | mm | 0.146 | printed | TABLE-US-00020 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 8.01 | mm | 0.032 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element4` (calculated 21.9183), `bf` (calculated 5.99069). The patent means something else, or
  the number was misread.
