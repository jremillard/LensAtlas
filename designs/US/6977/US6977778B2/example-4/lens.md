# Zoom lens for a digital camera with plastic lenses, 6.3-18 mm, f/2.82-4.9, example 4

- lens: US6977778B2/example-4
- source: US6977778B2
- example: Example 4, table 4 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.3 to 17.96
- f_number: 2.82 to 4.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Minolta Photo Imaging, Inc. from the patent "Image-taking apparatus". It has
10 elements and 6 aspheric surfaces. The focal length is 6.3 to 17.96 mm at f/2.82 to 4.9. The table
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

| position | focal length | F-number | d4 | d13 | d19 |
|---|---|---|---|---|---|
| 1 | 6.3 | 2.82 | 16.795 | 5.246 | 1.145158 |
| 2 | 10.64 | 3.59 | 7.486 | 10.952 | 1.145066 |
| 3 | 17.96 | 4.9 | 1.969 | 20.59 | 1.144477 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.648 | 1.8 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 5.645 | 3.2 | air | asphere |
| 3 | 10.861 | 2.4 | 1.62017 / 24.01 | element 2 |
| 4 | 25.37 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 7.9 | 3.056 | 1.53048 / 55.72 | element 3, asphere |
| 7 | -19.046 | 1 | air |  |
| 8 | 127.253 | 1.808 | 1.835 / 42.98 | element 4 |
| 9 | -5.668 | 0.01 | 1.514 / 42.83 | element 5 |
| 10 | -5.668 | 1.5 | 1.6727 / 32.17 | element 6 |
| 11 | 6.5 | 1.5 | air |  |
| 12 | 12.359 | 1.8 | 1.53048 / 55.72 | element 7, asphere |
| 13 | 44.765 | d13 | air | asphere |
| 14 | 19.099 | 2.381 | 1.53048 / 55.72 | element 8, asphere |
| 15 | -22.808 | 1.96 | air |  |
| 16 | infinity | 0.5 | 1.54426 / 69.6 | element 9 |
| 17 | infinity | 1 | air |  |
| 18 | infinity | 0.5 | 1.5168 / 64.2 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.2141403E-04 | -9.8315512E-07 | -1.2665146E-07 | 2.1892832E-09 |
| 2 | 0 | -4.1319057E-04 | 3.5767279E-06 | -1.0285107E-06 | 0 |
| 6 | 0 | -4.8507047E-04 | -3.6847986E-06 | -3.8677473E-07 | 5.3001741E-09 |
| 12 | 0 | -1.2302973E-03 | -3.4096106E-05 | -2.3506071E-06 | 0 |
| 13 | 0 | -9.039241E-04 | -2.9013757E-05 | -8.8562562E-07 | 0 |
| 14 | 0 | -2.0228644E-04 | 2.1015759E-06 | -4.8545406E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.3 | mm | 0.0252 | printed | Example 4, table 4 in text.md |
| f_2 | focal length | position 2 | 10.64 | mm | 0.0426 | printed | Example 4, table 4 in text.md |
| f_3 | focal length | position 3 | 17.96 | mm | 0.0718 | printed | Example 4, table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- epsilon in the patent is 1 + K; K here is epsilon - 1 (0 everywhere).
- A thin layer of cement (0.010 mm) is part of the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
