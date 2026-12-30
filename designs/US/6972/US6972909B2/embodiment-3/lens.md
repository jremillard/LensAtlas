# Zoom lens, 10 elements, 2.9 to 62.6 mm, f/1.85 to 3.77

- lens: US6972909B2/embodiment-3
- source: US6972909B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.9 to 62.6
- f_number: 1.85 to 3.77
- half_field_deg: 26.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 10 elements and 2 aspheric surfaces. The focal length is 2.9 to 62.6 mm at f/1.85
to 3.77, with a half field of 26.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 2.9 | 1.85 | 26.55 | 0.66 | 17.33 | 8.04 | 2.790936 |
| 2 | 18.59 | not given | not given | 12.88 | 5.12 | 4.06 | 6.767429 |
| 3 | 62.6 | 3.77 | not given | 16.32 | 1.67 | 9.53 | 1.31979 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.919 | 0.99 | 1.84666 / 23.9 | element 1 |
| 2 | 17.942 | 3.5 | 1.603112 / 60.6 | element 2 |
| 3 | -231.623 | 0.15 | air |  |
| 4 | 16.517 | 2.35 | 1.696797 / 55.5 | element 3 |
| 5 | 43.914 | d5 | air |  |
| 6 | 15.625 | 0.65 | 1.806098 / 40.9 | element 4 |
| 7 | 4.24 | 1.88 | air |  |
| 8 | -6.711 | 0.6 | 1.693501 / 53.2 | element 5 |
| 9 | 7.324 | 0.9 | air |  |
| 10 | 9.525 | 1.5 | 1.92286 / 18.9 | element 6 |
| 11 | 45.801 | d11 | air |  |
| 12 | infinity | 0.8 | air | stop |
| 13 | 7.502 | 3.5 | 1.583126 / 59.4 | element 7, asphere |
| 14 | -21.532 | 0.13 | air | asphere |
| 15 | 8.972 | 0.6 | 1.84666 / 23.9 | element 8 |
| 16 | 5.927 | d16 | air |  |
| 17 | 9.19 | 2.8 | 1.51633 / 64.1 | element 9 |
| 18 | -5.453 | 0.55 | 1.805181 / 25.4 | element 10 |
| 19 | -10.112 | 2 | air |  |
| 20 | infinity | 2.92 | 1.51633 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | -2.92179 | 6.52549E-04 | -1.76137E-05 | -4.33757E-07 | 6.90403E-08 | -2.47029E-09 |
| 14 | -3.04183 | 3.15051E-04 | -3.07169E-05 | 1.08332E-06 | 1.98508E-10 | -1.45553E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.9 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 18.59 | mm | 0.0744 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 62.6 | mm | 0.25 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
