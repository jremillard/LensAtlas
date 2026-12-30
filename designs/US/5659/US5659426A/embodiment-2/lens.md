# Zoom lens, 11 elements, 6.5 to 52 mm, f/2.75

- lens: US5659426A/embodiment-2
- source: US5659426A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.5 to 52
- f_number: 2.75
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 11 elements and 4 aspheric
surfaces. The focal length is 6.5 to 52 mm at f/2.75. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.5 | not given | not given | 0.80457 | 15.97931 | 5.15045 | 5.80356 |
| 2 | 30 | not given | not given | 11.58624 | 5.19763 | 8.68515 | 2.26885 |
| 3 | 52 | 2.75 | not given | 14.188 | 2.59588 | 4.06815 | 6.88586 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.91319 | 1 | 1.85504 / 23.83 | element 1 |
| 2 | 28 | 3.3 | 1.800858 / 45.37 | element 2 |
| 3 | -105.6638 | 0.1 | air |  |
| 4 | 16.26863 | 2.2 | 1.800858 / 45.37 | element 3 |
| 5 | 29.02864 | d5 | air |  |
| 6 | 21.62268 | 0.9 | 1.80832 / 46.5 | element 4 |
| 7 | 5.95909 | 2.6 | air |  |
| 8 | -7.76253 | 0.9 | 1.751509 / 52.3 | element 5 |
| 9 | 8.64659 | 2.2 | 1.85504 / 23.83 | element 6 |
| 10 | -74.36993 | d10 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | -111.52465 | 2.2 | 1.57125 / 56.04 | element 7, asphere |
| 13 | -16.57092 | 0.1 | air | asphere |
| 14 | 17.82037 | 4.8 | 1.54344 / 47.2 | element 8 |
| 15 | -9.31563 | 1 | 1.85504 / 23.83 | element 9 |
| 16 | -13.92172 | d16 | air |  |
| 17 | -48.03107 | 1 | 1.8393 / 37.34 | element 10 |
| 18 | 22.24873 | d18 | air |  |
| 19 | 62.786 | 3 | 1.51872 / 64.2 | element 11, asphere |
| 20 | -9.78884 | 5 | air | asphere |
| 21 | infinity | 4.52 | 1.54622 / 70.7 |  |
| 22 | infinity | 1.65 | 1.51872 / 64.2 |  |
| 23 | infinity | 0.95265 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -5.2779E-05 | -7.8025E-07 | 7.9088E-09 | 1E-20 |
| 13 | 0 | 3.1602E-05 | 3.3513E-07 | -7.1465E-09 | 1E-20 |
| 19 | 0 | -1.4466E-04 | 7.7631E-07 | 1.7114E-07 | 1E-20 |
| 20 | 0 | 1.223E-04 | 3.0096E-06 | 1.1846E-07 | 1E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 52 | mm | 0.208 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Index: The text says that the refractive index is at the e line.
