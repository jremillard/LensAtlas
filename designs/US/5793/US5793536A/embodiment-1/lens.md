# Zoom lens, 10 elements, 1 to 2.827 mm, f/3.59 to 5.67

- lens: US5793536A/embodiment-1
- source: US5793536A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.827
- f_number: 3.59 to 5.67
- half_field_deg: 41 to 16.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 10 elements and one aspheric
surface. The focal length is 1 to 2.827 mm at f/3.59 to 5.67, with a half field of 41 to 16.3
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
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d18 | d19 |
|---|---|---|---|---|---|---|
| 1 | 1 | 3.59 | 41 | 1.57725 | 0 | 1.58862 |
| 2 | 1.7 | not given | not given | 0.64592 | 0.22951 | 2.01389 |
| 3 | 2.827 | 5.67 | 16.3 | 0.11482 | 0.59928 | 2.69835 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.89 | 0.0777 | 1.796681 / 45.37 | element 1 |
| 2 | 0.7334 | 0.0015 | 1.50625 / 55.63 | element 2 |
| 3 | 0.6206 | 0.4275 | air | asphere |
| 4 | -8.2489 | 0.0729 | 1.716999 / 48.04 | element 3 |
| 5 | 2.8899 | 0.0049 | air |  |
| 6 | 1.4337 | 0.1992 | 1.79504 / 28.56 | element 4 |
| 7 | 28.1762 | d7 | air |  |
| 8 | infinity | 0.0243 | air | stop |
| 9 | 1.2946 | 0.136 | 1.603001 / 65.42 | element 5 |
| 10 | 7.4007 | 0.0049 | air |  |
| 11 | 1.0102 | 0.1457 | 1.603001 / 65.42 | element 6 |
| 12 | 4.9871 | 0.0049 | air |  |
| 13 | 0.8152 | 0.2089 | 1.5168 / 64.1 | element 7 |
| 14 | -2.7374 | 0.1117 | 1.834 / 37.17 | element 8 |
| 15 | 0.6125 | 0.0777 | air |  |
| 16 | 1.8649 | 0.0583 | 1.772789 / 49.45 | element 9 |
| 17 | 0.6291 | 0.2307 | 1.51823 / 58.9 | element 10 |
| 18 | -1.5181 | d18 | air |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.8657 | 1.5913E-01 | 2.751E-01 | -3.8247E-01 | 1.6736E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 1.7 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 2.827 | mm | 0.0113 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
