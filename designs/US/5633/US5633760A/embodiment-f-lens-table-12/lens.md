# Zoom lens, 7 elements, 28.381 to 54.879 mm, f/4 to 7.8

- lens: US5633760A/embodiment-f-lens-table-12
- source: US5633760A
- example: Embodiment f lens table 12, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.381 to 54.879
- f_number: 4 to 7.8
- half_field_deg: 38.45 to 21.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 7 elements and 2 aspheric
surfaces. The focal length is 28.381 to 54.879 mm at f/4 to 7.8, with a half field of 38.45 to 21.95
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
| 1 | 28.3813 | 4 | 38.45 | 11.7219 | 7.301111 |
| 2 | 40.186 | not given | not given | 6.1185 | 21.022915 |
| 3 | 54.8791 | 7.8 | 21.95 | 2.5116 | 38.102254 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -62.79 | 1.2558 | 1.7424 / 49.4 | element 1 |
| 2 | 24.5871 | 0.6279 | air | asphere |
| 3 | 43.4158 | 2.2604 | 1.7552 / 27.6 | element 2 |
| 4 | -29.5004 | 0.9418 | air |  |
| 5 | -21.8611 | 1.2558 | 1.80384 / 33.9 | element 3 |
| 6 | 18.2856 | 2.5116 | 1.48749 / 70.2 | element 4 |
| 7 | -18.2311 | 1.3814 | air |  |
| 8 | 48.1822 | 3.3907 | 1.5186 / 70.1 | element 5 |
| 9 | -11.3293 | 1.507 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -36.2278 | 3.3907 | 1.7424 / 49.4 | element 6, asphere |
| 12 | -25.7556 | 5.5255 | air |  |
| 13 | -10.4351 | 1.2558 | 1.58913 / 61.2 | element 7 |
| 14 | -94.1914 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 10.85 | 8.629E-05 | 5.315E-07 | -6.674E-09 | 2.603E-10 |
| 11 | -0.7271 | 4.247E-05 | 8.959E-08 | 1.758E-09 | 1.048E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.3813 | mm | 0.114 | printed | lens table of Embodiment f lens table 12 in text.md |
| f_2 | focal length | position 2 | 40.186 | mm | 0.161 | printed | lens table of Embodiment f lens table 12 in text.md |
| f_3 | focal length | position 3 | 54.8791 | mm | 0.22 | printed | lens table of Embodiment f lens table 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
