# Projection lens, 6 elements, 11.4 mm, f/1.85

- lens: US9696527B2/embodiment-1
- source: US9696527B2
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.4
- f_number: 1.85
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Sintai Optical and Asia Optical from the patent "Projection lens". It has 6
elements with 8 aspheric surfaces. The focal length is 11.4 mm at f/1.85.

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
| 1 | 16.774 | 3.189 | 1.53116 / 56.07 | asphere |
| 2 | 11.66 | 0.107 | air | asphere |
| 3 | 6.079 | 2.2 | 1.84666 / 23.82 | asphere |
| 4 | 7.218 | 1.818 | air | asphere |
| 5 | infinity | 2.406 | air | stop |
| 6 | -3.886 | 1.008 | 1.84666 / 23.82 |  |
| 7 | infinity | 3.317 | 1.816 / 46.62 |  |
| 8 | -7.922 | 0.122 | air |  |
| 9 | 29.079 | 4.206 | 1.53116 / 56.07 | asphere |
| 10 | -9.322 | 0.1 | air | asphere |
| 11 | 18.375 | 3.038 | 1.53116 / 56.07 | asphere |
| 12 | -64.246 | 0.4 | air | asphere |
| 13 | infinity | 13 | 1.7433 / 49.22 | plane plate |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 1.1 | 1.5 / 61.61 | plane plate |
| 16 | infinity | 0.3 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 5.0557 | 5.8438E-04 | -1.2589E-05 | 1.9912E-07 | -2.6761E-09 | 2.7457E-12 |
| 2 | 2.7905 | 1.329E-04 | -3.9084E-05 | 5.8789E-07 | 9.3087E-09 | 9.8224E-12 |
| 3 | -1.125 | -1.0966E-04 | -2.4639E-05 | 4.6756E-07 | 0 | 0 |
| 4 | -1.4889 | -3.0286E-04 | -2.6314E-05 | -9.1856E-07 | 0 | 0 |
| 9 | -35.578 | 4.9961E-06 | 6.7542E-07 | -7.3136E-09 | -7.0093E-11 | 2.3571E-13 |
| 10 | 0.047415 | 1.6022E-04 | 1.1273E-06 | 1.654E-08 | -9.7209E-12 | -9.1563E-14 |
| 11 | 1.2657 | 9.4695E-05 | -3.4377E-07 | 1.5525E-09 | 1.0998E-12 | 0 |
| 12 | -71.897 | 6.0104E-05 | -2.4976E-07 | 2.1497E-10 | 3.2602E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.4 | mm | 0.114 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints most indices with two or three decimals only. The Abbe numbers name the glasses,
  so the five-digit indices of these glasses are used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
