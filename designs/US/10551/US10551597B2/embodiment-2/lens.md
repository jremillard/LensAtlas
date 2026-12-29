# Camera lens, 6 elements, 6.08 mm, f/1.67

- lens: US10551597B2/embodiment-2
- source: US10551597B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.08
- f_number: 1.67
- half_field_deg: 30.262
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Telephoto lens assembly". It
has 6 elements and 2 aspheric surfaces. The focal length is 6.08 mm at f/1.67.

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
- Half field: 30.262 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.66 | 1.033 | 1.5 / 66 | element 1 |
| 2 | 3.4 | 4.029 | air |  |
| 3 | -3.61 | 1.866 | 1.88 / 35 | element 2 |
| 4 | -4.88 | 0.157 | air |  |
| 5 | infinity | 0.181 | air | stop |
| 6 | 12.3 | 1.645 | 1.51 / 78 | element 3 |
| 7 | -9.62 | 0.972 | air |  |
| 8 | 5.88 | 2.449 | 1.79 / 58 | element 4 |
| 9 | 14.89 | 0.415 | 1.94 / 22 | element 5 |
| 10 | 4.16 | 0.726 | air |  |
| 11 | 6.32 | 2.735 | 1.67 / 56 | element 6, asphere |
| 12 | -50.27 | 3.609 | air | asphere |
| 13 | infinity | 0.8 | 1.52 / 54.5 |  |
| 14 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.191 | -3.827E-04 | -2.211E-05 | -1.24E-05 | 3.623E-07 |
| 12 | -173.83 | -1.402E-06 | -1.023E-04 | -2.825E-06 | -2.334E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.08 | mm | 0.0243 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
