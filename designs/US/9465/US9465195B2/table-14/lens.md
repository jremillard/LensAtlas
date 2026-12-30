# Camera lens, 7 elements, 29.302 mm, f/2.89

- lens: US9465195B2/table-14
- source: US9465195B2
- example: Table 14, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.302
- f_number: 2.89
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 2 aspheric surfaces. The focal length is 29.302 mm at f/2.89.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.1104 | 0.81 | 1.688931 / 31.07 | element 1 |
| 2 | 10.4998 | 2.5 | 1.882997 / 40.76 | element 2 |
| 3 | 316.3598 | 0.25 | air |  |
| 4 | 100.6698 | 1 | 1.897063 / 22.78 | element 3 |
| 5 | 24.8923 | 2 | air |  |
| 6 | infinity | 3.86 | air | stop |
| 7 | -7.3107 | 1 | 1.568645 / 58.62 | element 4, asphere |
| 8 | -17.6134 | 0.31 | air | asphere |
| 9 | 23.8054 | 5 | 1.834807 / 42.71 | element 5 |
| 10 | -8.9116 | 0.25 | air |  |
| 11 | -8.5132 | 0.9 | 1.6727 / 32.1 | element 6 |
| 12 | 26.3603 | 4.7 | air |  |
| 13 | 30.4201 | 4 | 1.882997 / 40.76 | element 7 |
| 14 | 169.6677 | 2.48 | air |  |
| 15 | infinity | 2.8 | 1.55 / 55 |  |
| 16 | infinity | 6.69497 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 7 | 0 | -8.70036789E-04 | 3.28231387E-03 | -3.27418321E-04 | 3.00555114E-04 | -2.33901433E-04 | 7.05966748E-05 | -9.79502977E-06 |
| 8 | 0 | -1.08100854E-03 | 3.53783614E-03 | -8.32352726E-04 | 3.33987674E-04 | -8.59622839E-05 | -1.16991267E-06 | 3.51001918E-06 |

| surface | A10 |
|---|---|
| 7 | 5.23258248E-07 |
| 8 | -3.70112053E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.302 | mm | 0.117 | printed | lens table of Table 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
