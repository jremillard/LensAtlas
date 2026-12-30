# Zoom lens, 7 elements, 3.05 to 7.9 mm, f/2

- lens: US6762887B2/embodiment-2
- source: US6762887B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.05 to 7.9
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle zoom lens". It has 7
elements and 3 aspheric surfaces. The focal length is 3.05 to 7.9 mm at f/2. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d17 |
|---|---|---|---|---|---|---|
| 1 | 3.05 | 2 | not given | 9.688 | 7.282 | 1.685077 |
| 2 | 5.33 | not given | not given | 2.646 | 4.117 | 4.853548 |
| 3 | 7.9 | not given | not given | 1.781 | 0.548 | 8.425874 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.707 | 1.21 | 1.83932 / 36.9 | element 1 |
| 2 | 5.95 | 3.68 | air |  |
| 3 | -15.334 | 0.65 | 1.74678 / 49.1 | element 2 |
| 4 | 15.334 | 0.52 | air |  |
| 5 | 15.668 | 2.78 | 1.85504 / 23.6 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 9.501 | 5.01 | 1.73234 / 54.4 | element 4 |
| 9 | infinity | 0.71 | air | asphere |
| 10 | 12.352 | 2.75 | 1.57486 / 57.5 | element 5, asphere |
| 11 | -32.863 | 0.26 | air | asphere |
| 12 | -39.943 | 0.95 | 1.85504 / 23.6 | element 6 |
| 13 | 9.387 | 0.7 | air |  |
| 14 | 13.284 | 4.16 | 1.71615 / 53.6 | element 7 |
| 15 | -13.283 | 1 | air |  |
| 16 | infinity | 5 | 1.51825 / 63.9 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 3.194945E-05 | 7.946141E-08 | -2.655378E-09 | -8.293605E-13 |
| 10 | 1.3923914 | -3.78292E-04 | 3.873569E-06 | -4.943592E-07 | 5.139627E-09 |
| 11 | -123.0699077 | 1.827596E-04 | 1.136667E-05 | -4.40429E-07 | 5.679432E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.05 | mm | 0.0122 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 5.33 | mm | 0.0213 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 7.9 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
