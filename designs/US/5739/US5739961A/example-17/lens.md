# Zoom lens, 10 elements, 1 to 12.5 mm, f/1.85 to 2.61

- lens: US5739961A/example-17
- source: US5739961A
- example: Example 17, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.5
- f_number: 1.85 to 2.61
- half_field_deg: 34.9 to 3.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and one
aspheric surface. The focal length is 1 to 12.5 mm at f/1.85 to 2.61, with a half field of 34.9 to
3.19 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 34.9 | 0.17 | 4.81 | 1.9 | 0.890779 |
| 2 | 4.77 | not given | not given | 3.3 | 1.3 | 0.8 | 2.378998 |
| 3 | 12.5 | 2.61 | 3.195 | 4.65 | 0.35 | 1.47 | 1.320883 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.374 | 0.26 | 1.84666 / 23.8 | element 1 |
| 2 | 5.879 | 0.22 | air |  |
| 3 | 8.135 | 0.77 | 1.6968 / 55.5 | element 2 |
| 4 | -328.115 | 0.04 | air |  |
| 5 | 4.654 | 0.84 | 1.6968 / 55.5 | element 3 |
| 6 | 32.761 | d6 | air |  |
| 7 | 14.348 | 0.17 | 1.7725 / 49.6 | element 4 |
| 8 | 1.274 | 0.64 | air |  |
| 9 | -4.19 | 0.15 | 1.72 / 50.3 | element 5 |
| 10 | 2.642 | 0.24 | air |  |
| 11 | 2.735 | 0.52 | 1.84666 / 23.8 | element 6 |
| 12 | 12.897 | d12 | air |  |
| 13 | infinity | 0.33 | air | stop |
| 14 | 4.805 | 0.76 | 1.58313 / 59.4 | element 7, asphere |
| 15 | -5.572 | d15 | air |  |
| 16 | 5.229 | 0.17 | 1.84666 / 23.8 | element 8 |
| 17 | 2.186 | 0.74 | 1.51633 / 64.2 | element 9 |
| 18 | -5.525 | 0.22 | air |  |
| 19 | 39.747 | 0.41 | 1.48749 / 70.2 | element 10 |
| 20 | -6.422 | 1.09 | air |  |
| 21 | infinity | 1.09 | 1.51633 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0.00005656 | -7.386E-03 | -1.61E-04 | 8.074E-05 | -2.159E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 17 in text.md |
| f_2 | focal length | position 2 | 4.77 | mm | 0.0191 | printed | lens table of Example 17 in text.md |
| f_3 | focal length | position 3 | 12.5 | mm | 0.051 | printed | lens table of Example 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
