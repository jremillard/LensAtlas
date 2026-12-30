# Zoom lens for a digital camera with plastic lenses, 6.3-18 mm, f/2.83-4.9, example 1

- lens: US6977778B2/example-1
- source: US6977778B2
- example: Example 1, table 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.3 to 17.96
- f_number: 2.83 to 4.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Minolta Photo Imaging, Inc. from the patent "Image-taking apparatus". It has 8
elements and 6 aspheric surfaces. The focal length is 6.3 to 17.96 mm at f/2.83 to 4.9. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 6.3 | 2.83 | 18.953 | 4.182 | 2.253 | 1.076972 |
| 2 | 10.64 | 3.57 | 7.49 | 8.5 | 1.843 | 1.07738 |
| 3 | 17.96 | 4.9 | 1.162 | 15.731 | 0.448 | 1.080153 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -49.811 | 1.8 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 6.592 | 3.8 | air | asphere |
| 3 | 12.026 | 2.4 | 1.76182 / 26.61 | element 2 |
| 4 | 22.385 | d4 | air |  |
| 5 | infinity | 0.921 | air | stop |
| 6 | 6.748 | 3.5 | 1.8042 / 46.5 | element 3 |
| 7 | -14.297 | 0.01 | 1.514 / 42.83 | element 4 |
| 8 | -14.297 | 1.373 | 1.76182 / 26.61 | element 5 |
| 9 | 7.648 | 0.9 | air |  |
| 10 | 5.044 | 2 | 1.53048 / 55.72 | element 6, asphere |
| 11 | 5.901 | d11 | air | asphere |
| 12 | 18.125 | 2.7 | 1.53048 / 55.72 | element 7, asphere |
| 13 | -25.829 | d13 | air | asphere |
| 14 | infinity | 1 | 1.54426 / 69.6 | element 8 |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.7591991E-04 | -6.4950482E-06 | 5.4269906E-08 | -1.1988656E-11 |
| 2 | 0 | 9.6674742E-06 | -7.4344148E-06 | -2.1624316E-07 | 0 |
| 10 | 0 | -8.8845699E-04 | -7.3338461E-05 | -8.4030691E-06 | 0 |
| 11 | 0 | 1.5840302E-03 | -5.1100785E-05 | -1.0257398E-05 | 0 |
| 12 | 0 | -9.9503991E-05 | 5.1667889E-06 | -4.6404411E-07 | 0 |
| 13 | 0 | 2.2481787E-04 | -5.222115E-05 | 3.1075493E-06 | -8.4711411E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.3 | mm | 0.0252 | printed | Example 1, table 1 in text.md |
| f_2 | focal length | position 2 | 10.64 | mm | 0.0426 | printed | Example 1, table 1 in text.md |
| f_3 | focal length | position 3 | 17.96 | mm | 0.0718 | printed | Example 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- epsilon in the patent is 1 + K; K here is epsilon - 1 (0 everywhere).
- A thin layer of cement (0.010 mm) is part of the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
