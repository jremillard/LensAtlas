# Zoom lens, 6 elements, 6.5 to 21.4 mm, f/2.9 to 5.6

- lens: US7046452B2/embodiment-2
- source: US7046452B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.5 to 21.4
- f_number: 2.9 to 5.6
- half_field_deg: 37.95 to 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Three-group zoom lens". It has 6 elements and 6
aspheric surfaces. The focal length is 6.5 to 21.4 mm at f/2.9 to 5.6, with a half field of 37.95 to
12.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 6.5 | 2.9 | 37.95 | 20.2 | 7.23 | 4.39 | 0.005506 |
| 2 | 11.8 | not given | not given | 8.41 | 11.28 | 6.24 | 0.020637 |
| 3 | 21.4 | 5.6 | 12.5 | 3.19 | 24.57 | 3.73 | 0.018328 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -76.2814 | 1.3 | 1.80348 / 40.4 | element 1, asphere |
| 2 | 7.57 | 3.29 | air | asphere |
| 3 | 10.9496 | 2.09 | 1.92286 / 20.9 | element 2 |
| 4 | 18.0475 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 6.4101 | 4.51 | 1.56384 / 60.7 | element 3 |
| 7 | -12.4574 | 0.55 | 1.84666 / 23.8 | element 4 |
| 8 | -194.5556 | 1.75 | air |  |
| 9 | 9.0815 | 1 | 1.68893 / 31.1 | element 5, asphere |
| 10 | 7.9363 | d10 | air | asphere |
| 11 | 23.2221 | 1.72 | 1.56865 / 58.6 | element 6, asphere |
| 12 | -9954.0166 | d12 | air | asphere |
| 13 | infinity | 1.08 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.0343041 | -7.3743963E-04 | 2.6868807E-03 | -4.9548053E-04 | -6.6972376E-05 | 3.536157E-05 | -5.143472E-06 | 3.4199689E-07 |
| 2 | -4.1590285 | -8.9012942E-04 | 4.2960044E-03 | -6.9820683E-04 | -9.4802045E-06 | 9.5535816E-06 | 3.3181005E-07 | -1.3318254E-07 |
| 9 | 4.8470534 | -1.4566588E-03 | -7.195529E-04 | -2.5901617E-04 | -2.6392541E-04 | 6.489776E-05 | -4.8099062E-06 | -1.2605963E-06 |
| 10 | -12.4740811 | -1.9429562E-03 | 5.069537E-03 | -1.3592615E-03 | 5.1675229E-05 | -9.3622765E-06 | 2.7835884E-06 | 3.7131285E-08 |
| 11 | 0.006853 | -3.4380224E-03 | 8.199577E-04 | 3.3370902E-04 | -2.5874128E-04 | 6.2279941E-05 | -4.4904995E-06 | -5.8434119E-07 |
| 12 | -0.0152997 | -4.9538768E-03 | 3.4075383E-03 | -1.4756441E-03 | 3.8066861E-04 | -4.5791521E-05 | 2.2471336E-07 | 2.6860968E-07 |

| surface | A10 |
|---|---|
| 1 | -8.9507458E-09 |
| 2 | 3.4466571E-09 |
| 9 | -1.9996422E-07 |
| 10 | 3.6464083E-10 |
| 11 | 7.9505063E-08 |
| 12 | -4.4358639E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 11.8 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 21.4 | mm | 0.0856 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
