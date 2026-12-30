# Projection lens, 10 elements, 9.188 mm, f/1.5

- lens: US9690082B2/embodiment-1
- source: US9690082B2
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.188
- f_number: 1.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Sintai Optical and Asia Optical from the patent "Wide-angle projection lens".
It has 10 elements with 4 aspheric surfaces. The focal length is 9.188 mm at f/1.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 8.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.44 | 7 | 1.525 / 56.4 | asphere |
| 2 | 11.394 | 13.16 | air | asphere |
| 3 | -26.66 | 1.5 | 1.801 / 35.0 |  |
| 4 | 26.66 | 8.352 | air |  |
| 5 | 1000 | 7.62 | 1.834 / 37.2 |  |
| 6 | -36.68 | 0.115 | air |  |
| 7 | 28.33 | 5.39 | 1.8061 / 40.9 |  |
| 8 | 1000 | 13.97 | air |  |
| 9 | infinity | 6.416 | air | stop |
| 10 | -39.068 | 2.54 | 1.497 / 81.5 |  |
| 11 | -11.452 | 0.6 | 1.72151 / 29.2 |  |
| 12 | 108.75 | 0.1 | air |  |
| 13 | 26.402 | 0.6 | 1.834 / 37.2 |  |
| 14 | 13.452 | 4.6 | 1.497 / 81.5 |  |
| 15 | -33.24 | 1.472 | air |  |
| 16 | 94.26 | 2.03 | 1.8061 / 40.9 |  |
| 17 | -97.26 | 0.14 | air |  |
| 18 | 39.35 | 6.67 | 1.525 / 56.4 | asphere |
| 19 | -20.952 | 4.87 | air | asphere |
| 20 | infinity | 17 | 1.5168 / 64.2 | plane plate |
| 21 | infinity | 0.65 | 1.48749 / 70.2 | plane plate |
| 22 | infinity | 1.005 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.89319 | -1.02E-05 | 1.57E-08 | -9.54E-12 | -1.38E-14 |
| 2 | -0.69065 | 7.6E-06 | -4.2E-08 | -1E-09 | -2.4E-12 |
| 18 | 0 | -3.61E-05 | 1.76E-08 | 1.36E-09 | 7.93E-12 |
| 19 | -0.72376 | -4.99E-06 | -8.17E-08 | -9.32E-10 | 3.46E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.188 | mm | 0.0919 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced, the picture is blurred off the axis, to about 0.2 mm at 32 degrees and 0.3 mm at the edge
  of the field, more than the curves the text describes would allow. The aspheric table probably has
  a misprint. No single digit or sign cures it, so the table is kept as printed.
- The table prints A4 of surface 18 as +3.61E-05. The sign is a misprint: the second embodiment has
  the same lens with -3.73E-05, and as printed the lens is badly blurred (blur of 6 % of the focal
  length on the axis). With the minus sign the rest of the blur comes from the rounded numbers: the
  image lies 0.2 mm before the printed distance.
- The patent prints most indices with two or three decimals only. The Abbe numbers name the glasses,
  so the five-digit indices of these glasses are used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
