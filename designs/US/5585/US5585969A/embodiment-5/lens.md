# Zoom lens, 17 elements, 29 to 203.98 mm, f/3.6 to 5.9

- lens: US5585969A/embodiment-5
- source: US5585969A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 203.98
- f_number: 3.6 to 5.9
- half_field_deg: 36.7 to 6.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 17 elements and 2 aspheric
surfaces. The focal length is 29 to 203.98 mm at f/3.6 to 5.9, with a half field of 36.7 to 6.05
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.6 | 36.7 | 1.86 | 18.37 | 1.32 | 10.33 | 39.514478 |
| 2 | 49.99 | not given | not given | 15.41 | 13.36 | 2.7 | 7.9 | 48.183499 |
| 3 | 203.98 | 5.9 | 6.05 | 39.2 | 1.54 | 7.55 | 1.49 | 66.647182 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.95 | 2 | 1.84666 / 23.8 | element 1 |
| 2 | 60.991 | 9 | 1.618 / 63.4 | element 2 |
| 3 | -518.12 | 0.12 | air |  |
| 4 | 51.06 | 5.5 | 1.713 / 53.8 | element 3 |
| 5 | 155.57 | d5 | air |  |
| 6 | 125.968 | 1.2 | 1.726 / 53.6 | element 4 |
| 7 | 14.83 | 5.8 | air |  |
| 8 | -45.71 | 1.1 | 1.804 / 46.6 | element 5 |
| 9 | 52.639 | 0.1 | air |  |
| 10 | 26.146 | 4.6 | 1.84666 / 23.9 | element 6 |
| 11 | -37.002 | 0.71 | air |  |
| 12 | -28.05 | 1.1 | 1.883 / 40.8 | element 7 |
| 13 | 58.411 | d13 | air |  |
| 14 | infinity | 0 | air | stop |
| 15 | 23.692 | 1.15 | 1.84666 / 23.8 | element 8 |
| 16 | 15.865 | 4.47 | 1.62299 / 58.2 | element 9 |
| 17 | -587.291 | 0.12 | air |  |
| 18 | 30.612 | 3.2 | 1.49782 / 66.8 | element 10, asphere |
| 19 | -59.203 | d19 | air |  |
| 20 | -46.719 | 3.82 | 1.834 / 37.2 | element 11 |
| 21 | -12.645 | 1.1 | 1.804 / 46.6 | element 12 |
| 22 | 125.734 | d22 | air |  |
| 23 | 64.646 | 4.41 | 1.6968 / 55.5 | element 13 |
| 24 | -24.112 | 1.2 | 1.84666 / 23.9 | element 14 |
| 25 | -35.91 | 0.18 | air |  |
| 26 | 89.655 | 4.04 | 1.48749 / 70.2 | element 15 |
| 27 | -28.938 | 0.53 | air | asphere |
| 28 | -26.745 | 5.48 | 1.57501 / 41.5 | element 16 |
| 29 | -12.53 | 1.2 | 1.804 / 46.6 | element 17 |
| 30 | 18507.355 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | -1.489448E-05 | -2.616801E-08 | -4.297861E-11 | 0 |
| 27 | 0 | -1.8986E-07 | -6.740544E-08 | 2.211968E-10 | -3.578065E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 49.99 | mm | 0.2 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 203.98 | mm | 0.816 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
