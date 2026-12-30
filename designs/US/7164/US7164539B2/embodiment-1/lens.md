# Zoom lens, 6 elements, 6.25 to 17.25 mm

- lens: US7164539B2/embodiment-1
- source: US7164539B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.25 to 17.25
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Three-group zoom lens". It has 6 elements and 4
aspheric surfaces. The focal length is 6.25 to 17.25 mm. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 6.25 | not given | not given | 16.93 | 6.36 |
| 2 | 8.75 | not given | not given | 10.64 | 8.87 |
| 3 | 17.25 | not given | not given | 2.89 | 17.38 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 167.0997 | 1.1 | 1.80348 / 40.4 | element 1, asphere |
| 2 | 5.9421 | 2.51 | air | asphere |
| 3 | 9.6462 | 2.07 | 1.92286 / 20.9 | element 2 |
| 4 | 17.7149 | d4 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 6.134 | 3.4 | 1.744 / 44.8 | element 3 |
| 7 | -6.134 | 0.56 | 1.72825 / 28.5 | element 4 |
| 8 | 9.0753 | 0.88 | air |  |
| 9 | 6.2072 | 1.43 | 1.50842 / 56.4 | element 5, asphere |
| 10 | 8.1134 | d10 | air | asphere |
| 11 | 45.8165 | 1.82 | 1.50842 / 56.4 | element 6 |
| 12 | -24.5862 | 3.76 | air |  |
| 13 | infinity | 0.85 | 1.5168 / 64.2 | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.3768198 | -1.1297385E-04 | 1.0626017E-03 | -2.7248054E-04 | -5.4556828E-06 | 8.4524491E-06 | 1.303765E-07 | -2.5312792E-07 |
| 2 | 0.0110541 | -2.6336681E-04 | 1.1715835E-03 | -4.2952706E-04 | 1.1259434E-05 | 6.885123E-06 | 4.6507584E-07 | -1.915954E-07 |
| 9 | -2.424456 | 0 | 1.0273544E-03 | 0 | -7.2795666E-05 | 0 | -8.5429785E-06 | 0 |
| 10 | -4.894691 | 0 | 3.5289284E-03 | 0 | -5.1741885E-05 | 0 | -6.2610772E-06 | 0 |

| surface | A10 |
|---|---|
| 1 | 1.9750514E-08 |
| 2 | -9.995576E-09 |
| 9 | -2.6079221E-08 |
| 10 | -2.2016626E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.25 | mm | 0.025 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 8.75 | mm | 0.035 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 17.25 | mm | 0.069 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
