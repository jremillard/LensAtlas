# Zoom lens, 7 elements, 28.401 to 54.92 mm, f/4.1 to 7.9

- lens: US5633760A/embodiment-3
- source: US5633760A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.401 to 54.92
- f_number: 4.1 to 7.9
- half_field_deg: 38 to 22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 7 elements and 2 aspheric
surfaces. The focal length is 28.401 to 54.92 mm at f/4.1 to 7.9, with a half field of 38 to 22
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d14 |
|---|---|---|---|---|---|
| 1 | 28.4013 | 4.1 | 38 | 12.5469 | 6.864216 |
| 2 | 40.2782 | not given | not given | 6.9554 | 20.285624 |
| 3 | 54.9201 | 7.9 | 22 | 3.3906 | 36.831776 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -87.71 | 1.507 | 1.7433 / 49.3 | element 1 |
| 2 | 54.241 | 6.0278 | air | asphere |
| 3 | 22.1377 | 2.6372 | 1.62588 / 35.7 | element 2 |
| 4 | -37.7897 | 0.7535 | air |  |
| 5 | -15.4057 | 3.2023 | 1.72342 / 37.9 | element 3 |
| 6 | 13.9738 | 2.7628 | 1.50137 / 56.4 | element 4 |
| 7 | -18.9375 | 0.1256 | air |  |
| 8 | 29.4218 | 2.386 | 1.48749 / 70.4 | element 5 |
| 9 | -17.0143 | 1.507 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -31.1612 | 3.3907 | 1.7433 / 49.3 | element 6, asphere |
| 12 | -21.0138 | 4.6465 | air |  |
| 13 | -10.2781 | 1.2558 | 1.6516 / 58.5 | element 7 |
| 14 | -76.015 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.23 | 3.267E-05 | -1.395E-07 | 2.415E-09 | -1.632E-11 |
| 11 | 0.63 | 3.82E-05 | 2.28E-07 | -1.741E-09 | 4.222E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.4013 | mm | 0.114 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 40.2782 | mm | 0.161 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 54.9201 | mm | 0.22 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
