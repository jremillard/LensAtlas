# Zoom lens, 10 elements, 6.84 to 19.52 mm, f/4.01 to 5.61

- lens: US8405914B2/example-3
- source: US8405914B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.84 to 19.52
- f_number: 4.01 to 5.61
- half_field_deg: 29.7 to 11.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens and image pickup apparatus". It
has 10 elements and 8 aspheric surfaces. The focal length is 6.84 to 19.52 mm at f/4.01 to 5.61,
with a half field of 29.7 to 11.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.84 | 4.01 | 29.7 | 0.5 | 4.931 | 4.64 | 4.003 | 4.356 | 0.613051 |
| 2 | 11.5 | 4.61 | 18.8 | 2.484 | 2.947 | 2.894 | 3.58 | 6.525 | 0.591321 |
| 3 | 19.52 | 5.61 | 11.3 | 4.035 | 1.397 | 0.5 | 2 | 10.5 | 0.618361 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.051 | 0.6 | 1.94595 / 18 | element 1 |
| 2 | 38.191 | 0.57 | air |  |
| 3 | infinity | 7.25 | 1.84666 / 23.8 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 11.772 | 2.68 | 1.80139 / 45.4 | element 2, asphere |
| 6 | -15.869 | d6 | air | asphere |
| 7 | -17.08 | 0.5 | 1.90366 / 31.3 | element 3 |
| 8 | 9.873 | 0.75 | air |  |
| 9 | -16.08 | 0.5 | 1.72916 / 54.7 | element 4 |
| 10 | 5.89 | 1.21 | 1.94595 / 18 | element 5 |
| 11 | 19.71 | d11 | air |  |
| 12 | infinity | 0.94 | air | stop |
| 13 | 12.112 | 1.28 | 1.6935 / 53.2 | element 6, asphere |
| 14 | 103.878 | d14 | air | asphere |
| 15 | 7.244 | 2.79 | 1.58332 / 59.3 | element 7, asphere |
| 16 | -20.372 | 0.66 | air | asphere |
| 17 | 153.686 | 0.55 | 1.90366 / 31.3 | element 8 |
| 18 | 5.506 | 1.85 | 1.497 / 81.6 | element 9 |
| 19 | -8.596 | d19 | air |  |
| 20 | -143.316 | 1.67 | 1.53048 / 55.7 | element 10, asphere |
| 21 | 11.262 | d21 | air | asphere |
| 22 | infinity | 1.2 | 1.51633 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -9.60158E-05 | 1.72395E-06 | -1.13804E-07 | 2.0199E-09 |
| 6 | 0 | 1.61581E-04 | 2.84909E-06 | -2.2254E-07 | 4.75485E-09 |
| 13 | 0 | 7.78907E-04 | -3.78182E-05 | 1.78935E-05 | -1.64883E-06 |
| 14 | 0 | 9.68317E-04 | -5.32543E-05 | 2.27607E-05 | -1.86224E-06 |
| 15 | 0 | -2.62866E-04 | -5.04618E-06 | -1.28224E-07 | 1.55E-07 |
| 16 | 0 | 4.2461E-04 | 4.38495E-05 | -1.32002E-05 | 1.35719E-06 |
| 20 | 0 | 9.97729E-04 | 1.43661E-04 | -2.00891E-05 | 1.70862E-06 |
| 21 | 0 | 1.18287E-03 | 1.8481E-04 | -2.59074E-05 | 2.48461E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.84 | mm | 0.0274 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.75 | mm | 0.023 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 29.7 deg, position 1 | 3.32 | mm | 0.0664 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 19.52 | mm | 0.0781 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
