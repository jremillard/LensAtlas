# Zoom lens, 6 elements, 6.25 to 17.19 mm

- lens: US7164539B2/embodiment-1-lens-table-3
- source: US7164539B2
- example: Embodiment 1 lens table 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.25 to 17.19
- f_number: not given
- half_field_deg: 8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Three-group zoom lens". It has 6 elements and 4
aspheric surfaces. The focal length is 6.25 to 17.19 mm, with a half field of 8 degrees. The table
gives 3 positions.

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
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 6.25 | not given | 8 | 16.96 | 6.44 |
| 2 | 8.75 | not given | not given | 10.8 | 8.93 |
| 3 | 17.19 | not given | not given | 3.25 | 17.34 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 189.3226 | 1.1 | 1.80348 / 40.4 | element 1, asphere |
| 2 | 6.1555 | 2.49 | air | asphere |
| 3 | 8.9423 | 2.3 | 1.92286 / 20.9 | element 2 |
| 4 | 14.5373 | d4 | air |  |
| 5 | infinity | 0.51 | air | stop |
| 6 | 5.9927 | 3.21 | 1.72 / 50.2 | element 3 |
| 7 | -5.9927 | 0.56 | 1.6727 / 32.1 | element 4 |
| 8 | 7.8606 | 0.5 | air |  |
| 9 | 5.959 | 1.6 | 1.50842 / 56.4 | element 5, asphere |
| 10 | 7.8215 | d10 | air | asphere |
| 11 | 105.0026 | 1.88 | 1.50842 / 56.4 | element 6 |
| 12 | -18.0101 | 3.66 | air |  |
| 13 | infinity | 1.05 | 1.5168 / 64.2 | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.375999 | 2.4508838E-05 | 1.0295678E-03 | -2.1404924E-04 | -1.0032605E-05 | 7.7873474E-06 | 1.772572E-07 | -2.53584E-07 |
| 2 | 0.1871898 | -1.3637633E-04 | 1.2262327E-03 | -3.9829346E-04 | 1.3298525E-05 | 8.0117067E-06 | 3.0152659E-07 | -2.401798E-07 |
| 9 | -1.0756257 | 0 | 2.7158589E-04 | 0 | -7.1240365E-05 | 0 | -8.6191785E-06 | 0 |
| 10 | -4.3388315 | 0 | 3.5778934E-03 | 0 | -4.5225427E-05 | 0 | -6.2148798E-06 | 0 |

| surface | A10 |
|---|---|
| 1 | 2.025085E-08 |
| 2 | -9.0939892E-09 |
| 9 | -2.9501283E-08 |
| 10 | -2.3872097E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.25 | mm | 0.025 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_2 | focal length | position 2 | 8.75 | mm | 0.035 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_3 | focal length | position 3 | 17.19 | mm | 0.0688 | printed | lens table of Embodiment 1 lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
