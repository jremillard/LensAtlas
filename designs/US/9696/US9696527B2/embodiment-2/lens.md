# Projection lens, 6 elements, 11.4 mm, f/1.65

- lens: US9696527B2/embodiment-2
- source: US9696527B2
- example: Embodiment 2, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.4
- f_number: 1.65
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Sintai Optical and Asia Optical from the patent "Projection lens". It has 6
elements with 8 aspheric surfaces. The focal length is 11.4 mm at f/1.65.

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
- Field: image heights up to 5.45.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.883 | 3.948 | 1.53116 / 56.07 | asphere |
| 2 | 11.099 | 0.1 | air | asphere |
| 3 | 5.273 | 2.2 | 1.84666 / 23.82 | asphere |
| 4 | 5.35 | 3.536 | air | asphere |
| 5 | infinity | 2.334 | air | stop |
| 6 | -5.071 | 1.2 | 1.84666 / 23.82 |  |
| 7 | 146.441 | 3.461 | 1.816 / 46.62 |  |
| 8 | -9.037 | 0.1 | air |  |
| 9 | 29.406 | 4.716 | 1.53116 / 56.07 | asphere |
| 10 | -9.545 | 0.1 | air | asphere |
| 11 | 17.466 | 3.875 | 1.53116 / 56.07 | asphere |
| 12 | -437.397 | 0.4 | air | asphere |
| 13 | infinity | 13 | 1.7433 / 49.22 | plane plate |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 1.1 | 1.5 / 61.61 | plane plate |
| 16 | infinity | 0.3 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 6.3972 | 6.9066E-04 | -1.1468E-05 | 2.4488E-07 | -2.5913E-09 | 1.4982E-11 |
| 2 | 2.6989 | 4.4014E-04 | -5.2109E-07 | 3.7665E-07 | 0 | 0 |
| 3 | -1.102 | -1.6542E-05 | 7.2403E-06 | 4.8321E-07 | 0 | 0 |
| 4 | -1.5775 | 2.1374E-04 | 1.0688E-05 | 5.8529E-07 | 0 | 0 |
| 9 | -15.124 | -6.4975E-05 | 2.6856E-07 | -5.452E-09 | -7.4682E-11 | 3.4106E-14 |
| 10 | 0.087978 | 1.3607E-04 | 3.3736E-07 | 8.4816E-09 | 1.0038E-11 | 1.3157E-13 |
| 11 | 0.027252 | 5.195E-05 | -2.3653E-07 | -1.6078E-09 | -2.571E-12 | -6.7751E-13 |
| 12 | -68.87 | 3.1248E-05 | -4.4628E-07 | -8.3732E-09 | -7.4906E-11 | 6.8017E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.4 | mm | 0.114 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints most indices with two or three decimals only. The Abbe numbers name the glasses,
  so the five-digit indices of these glasses are used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
