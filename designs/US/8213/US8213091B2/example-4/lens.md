# Projection zoom lens, 12 elements, 14.2 to 17.31 mm, f/1.65 to 1.73

- lens: US8213091B2/example-4
- source: US8213091B2
- example: Example 4, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.2 to 17.31
- f_number: 1.65 to 1.73
- half_field_deg: 36.25
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Wide-angle projection zoom lens and projection
display device". It has 12 elements with 2 aspheric surfaces. The focal length is 14.2 to 17.31 mm
at f/1.65 to 1.73, with a half field of 36.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/1.65 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d12 | d16 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.2 | 1.65 | 36.25 | 17.02 | 15.84 | 3.69 | 1 | 0.004957633 |
| 2 | not given | not given | not given | 9.75 | 20.5 | 2.23 | 5.07 | -0.02556135 |
| 3 | 17.31 | 1.73 | not given | 2.17 | 24.22 | 1.5 | 9.66 | -0.06387998 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.524 / 59.8 | plane plate |
| 2 | infinity | 2 | air |  |
| 3 | -35.384 | 5 | 1.491 / 57.5 | asphere |
| 4 | -37.719 | 8.13 | air | asphere |
| 5 | -139.481 | 1.8 | 1.7174 / 29.5 |  |
| 6 | 20.436 | 7.85 | air |  |
| 7 | -53.671 | 1.6 | 1.4875 / 70.2 |  |
| 8 | 57.748 | 3.05 | air |  |
| 9 | 48.114 | 6.16 | 1.7618 / 26.5 |  |
| 10 | -56.837 | d10 | air |  |
| 11 | 61.84 | 2.93 | 1.7859 / 44.2 |  |
| 12 | -4024.023 | d12 | air |  |
| 13 | -20.663 | 1.2 | 1.5814 / 40.7 |  |
| 14 | -34.937 | 0.3 | air |  |
| 15 | 272.377 | 2.84 | 1.713 / 53.9 |  |
| 16 | -45.535 | d16 | air |  |
| 17 | 261.226 | 1.2 | 1.8467 / 23.8 |  |
| 18 | 47.535 | 2.42 | air |  |
| 19 | -49.194 | 1.4 | 1.8467 / 23.8 |  |
| 20 | 46.982 | 5.38 | 1.497 / 81.6 |  |
| 21 | -31.696 | 0.29 | air |  |
| 22 | 122.918 | 4.17 | 1.8044 / 39.6 |  |
| 23 | -55.998 | d23 | air |  |
| 24 | 39.013 | 5.17 | 1.7432 / 49.3 |  |
| 25 | -315.245 | 10.5 | air |  |
| 26 | infinity | 24.1 | 1.5163 / 64.1 | plane plate |
| 27 | infinity | d27 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -9.74961 | 4.098289E-05 | -9.152886E-08 | 1.894436E-10 | -2.676731E-13 | 2.413109E-16 | -1.001205E-19 |
| 4 | -13.551552 | 3.614807E-05 | -5.867228E-08 | 3.545471E-11 | 1.064074E-13 | -2.411602E-16 | 1.354388E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.2 | mm | 0.0568 | printed | Table 4 |
| f_3 | focal length | position 3 | 17.31 | mm | 0.0692 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 and 2 are the parallel plate Q1, Q2 in front of the lens. Surface n of the patent is
  surface n+2 here.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
