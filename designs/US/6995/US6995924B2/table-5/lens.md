# Zoom lens, 6 elements, 6.6 to 24.2 mm, f/2.9 to 5.8

- lens: US6995924B2/table-5
- source: US6995924B2
- example: Table 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.6 to 24.2
- f_number: 2.9 to 5.8
- half_field_deg: 37.8 to 11.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom lens". It has 6 elements and 6 aspheric
surfaces. The focal length is 6.6 to 24.2 mm at f/2.9 to 5.8, with a half field of 37.8 to 11.1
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
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 6.6 | 2.9 | 37.8 | 24.63 | 6.73 | 0.01646 |
| 2 | 12.5 | not given | not given | 11.07 | 14.48 | 0.01928 |
| 3 | 24.2 | 5.8 | 11.1 | 3.81 | 29.71 | 0.021943 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5105.97 | 1.63 | 1.80348 / 40.4 | element 1, asphere |
| 2 | 7.2341 | 3.8 | air | asphere |
| 3 | 13.0616 | 3.11 | 1.92286 / 18.9 | element 2 |
| 4 | 23.7108 | d4 | air |  |
| 5 | infinity | 0.58 | air | stop |
| 6 | 8.4581 | 5.67 | 1.713 / 53.8 | element 3 |
| 7 | -35.2321 | 1.02 | 1.84666 / 23.8 | element 4 |
| 8 | 8.8613 | 0.155 | air |  |
| 9 | 8.2876 | 3.88 | 1.68893 / 31.1 | element 5, asphere |
| 10 | 37.6498 | d10 | air | asphere |
| 11 | -99.2157 | 2.32 | 1.5168 / 64.2 | element 6, asphere |
| 12 | -14.273 | 6.01 | air | asphere |
| 13 | infinity | 1 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.5601 | 1.7943E-05 | 5.4813E-04 | -1.0746E-04 | -3.861E-06 | 3.1247E-06 | -3.377E-07 | 1.3013E-08 |
| 2 | -1.22093 | -4.2011E-05 | 9.2119E-04 | -1.4507E-04 | -2.6578E-06 | 2.5815E-06 | -1.4281E-09 | -3.3589E-08 |
| 9 | -4.4652 | 0 | 7.803E-04 | 0 | -1.9405E-05 | 0 | 1.4712E-07 | 0 |
| 10 | -1.43809 | 0 | 4.9575E-04 | 0 | 5.5959E-06 | 0 | -4.3438E-08 | 0 |
| 11 | 0.0244 | -5.0064E-04 | 1.3167E-04 | -5.7707E-05 | 8.2414E-06 | 7.1311E-08 | -4.1044E-08 | -7.4509E-10 |
| 12 | 0.4509 | -1.5774E-04 | 1.0006E-04 | 2.4604E-06 | -3.5696E-07 | -2.32E-07 | 1.2663E-07 | 3.3138E-10 |

| surface | A10 |
|---|---|
| 1 | -9.1717E-11 |
| 2 | 1.9861E-09 |
| 9 | -1.1524E-08 |
| 10 | -8.4156E-09 |
| 11 | 1.3686E-09 |
| 12 | -2.8194E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.6 | mm | 0.051 | printed | lens table of Table 5 in text.md |
| f_2 | focal length | position 2 | 12.5 | mm | 0.051 | printed | lens table of Table 5 in text.md |
| f_3 | focal length | position 3 | 24.2 | mm | 0.0968 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
