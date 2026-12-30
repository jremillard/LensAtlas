# Zoom lens, 17 elements, 29 to 203.95 mm, f/4.1 to 5.9

- lens: US5585969A/embodiment-2
- source: US5585969A
- example: Second numerical embodiment, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 203.95
- f_number: 4.1 to 5.9
- half_field_deg: 36.75 to 6.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 17 elements and 2 aspheric
surfaces. The focal length is 29 to 203.95 mm at f/4.1 to 5.9, with a half field of 36.75 to 6.05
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
| 1 | 29 | 4.1 | 36.75 | 1.81 | 18.74 | 1.31 | 11.53 | 39.42096 |
| 2 | 49.99 | not given | not given | 14.28 | 13.74 | 2.68 | 8.48 | 47.188505 |
| 3 | 203.95 | 5.9 | 6.05 | 35.54 | 1.5 | 6.38 | 1.49 | 63.001504 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.53 | 2 | 1.84666 / 23.8 | element 1 |
| 2 | 57.307 | 9 | 1.618 / 63.4 | element 2 |
| 3 | -408.28 | 0.12 | air |  |
| 4 | 44.684 | 5.5 | 1.713 / 53.8 | element 3 |
| 5 | 124.471 | d5 | air |  |
| 6 | 131.226 | 1.2 | 1.726 / 53.6 | element 4 |
| 7 | 14.298 | 5.8 | air |  |
| 8 | -39.85 | 1.1 | 1.804 / 46.6 | element 5 |
| 9 | 51.144 | 0.1 | air |  |
| 10 | 25.296 | 4.6 | 1.84666 / 23.9 | element 6 |
| 11 | -34.838 | 0.71 | air |  |
| 12 | -26.253 | 1.1 | 1.883 / 40.8 | element 7 |
| 13 | 60.063 | d13 | air |  |
| 14 | infinity | 0 | air | stop |
| 15 | 21.965 | 1.15 | 1.84666 / 23.8 | element 8 |
| 16 | 14.777 | 4.47 | 1.62299 / 58.2 | element 9 |
| 17 | -165.447 | 0.12 | air |  |
| 18 | 35.972 | 3.31 | 1.49782 / 66.8 | element 10, asphere |
| 19 | -40.25 | d19 | air |  |
| 20 | -47.841 | 3.3 | 1.834 / 37.2 | element 11 |
| 21 | -11.881 | 1.1 | 1.804 / 46.6 | element 12 |
| 22 | 70.329 | d22 | air |  |
| 23 | 86.446 | 3.86 | 1.6968 / 55.5 | element 13 |
| 24 | -25.158 | 1.2 | 1.84666 / 23.9 | element 14 |
| 25 | -38.099 | 0.18 | air |  |
| 26 | 90.733 | 4 | 1.48749 / 70.2 | element 15 |
| 27 | -26.959 | 0.03 | air | asphere |
| 28 | -32.312 | 5.68 | 1.57501 / 41.5 | element 16 |
| 29 | -12.456 | 1.2 | 1.804 / 46.6 | element 17 |
| 30 | 500.382 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | -2.437779E-05 | -4.643977E-08 | -2.391433E-11 | 0 |
| 27 | 0 | -1.8986E-07 | -6.740544E-08 | 2.211968E-10 | -3.578065E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Lens table 2 in text.md |
| f_2 | focal length | position 2 | 49.99 | mm | 0.2 | printed | lens table of Lens table 2 in text.md |
| f_3 | focal length | position 3 | 203.95 | mm | 0.816 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
