# Zoom lens, 7 elements, 4.4 to 11 mm, f/2.8 to 4.6

- lens: US6191896B1/example-3
- source: US6191896B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 11
- f_number: 2.8 to 4.6
- half_field_deg: 36.05 to 16.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 7 elements and one aspheric surface. The focal length is 4.4 to 11 mm at f/2.8 to 4.6,
with a half field of 36.05 to 16.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 2.8 | 36.05 | 5.98 | 0.7 | 2.8 | 0.8 | 2.437372 |
| 2 | 7.5 | not given | not given | 2.25 | 1.7 | 1.8 | 3.45 | 2.422445 |
| 3 | 11 | 4.6 | 16.2 | 0.8 | 2.7 | 0.8 | 6.14 | 2.333031 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.456 | 1.63 | 1.846659 / 23.8 | element 1 |
| 2 | -63.039 | 0.2 | air |  |
| 3 | 38.338 | 1 | 1.731271 / 51.4 | element 2 |
| 4 | 6 | 1.78 | air |  |
| 5 | -24.948 | 1 | 1.66532 / 55.4 | element 3, asphere |
| 6 | 8.68 | d6 | air |  |
| 7 | 16.559 | 2.5 | 1.487 / 70.4 | element 4 |
| 8 | -7.743 | 0.2 | air |  |
| 9 | 4.507 | 1.47 | 1.487 / 70.4 | element 5 |
| 10 | 71.146 | 0.7 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -10.16 | 1 | 1.731623 / 27.7 | element 6 |
| 13 | 13.142 | d13 | air |  |
| 14 | 5.24 | 1.82 | 1.583126 / 59.4 | element 7 |
| 15 | -891.564 | d15 | air | asphere |
| 16 | infinity | 3 | 1.51633 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -5.69394E-04 | 3.49652E-05 | -4.54411E-06 | 1.18831E-07 |
| 15 | 0 | 3.27203E-03 | 1.35228E-04 | -2.19414E-05 | 1.41772E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 7.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 11 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Added after a second look at the text: the aspheric terms that the first reading had lost (surface
  5: A4, A6, A8, A10).
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
