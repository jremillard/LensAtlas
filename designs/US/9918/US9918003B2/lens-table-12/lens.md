# Camera lens, 6 elements, 15 mm, f/2.88

- lens: US9918003B2/lens-table-12
- source: US9918003B2
- example: Lens table 12, in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Control apparatus, image pickup apparatus,
image pickup system, lens apparatus, control method, and non-transitory computer-readable storage
medium". It has 6 elements and 12 aspheric surfaces. The focal length is 15 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.009 | 1.15 | 1.6968 / 55.5 | element 1, asphere |
| 2 | 7.508 | 2.75 | air | asphere |
| 3 | 3.702 | 1.55 | 1.5924 / 68.3 | element 2, asphere |
| 4 | 88.71 | 0.5 | air | asphere |
| 5 | 7.031 | 0.8 | 1.80518 / 25.4 | element 3, asphere |
| 6 | 3.311 | 0.43 | air | asphere |
| 7 | infinity | 1.56 | air | stop |
| 8 | -9.083 | 1.2 | 1.64 / 60.1 | element 4, asphere |
| 9 | 25.053 | 0.59 | air | asphere |
| 10 | 7.503 | 1.65 | 1.5924 / 68.3 | element 5, asphere |
| 11 | 15.709 | 1.37 | air | asphere |
| 12 | 5.989 | 1 | 1.84666 / 23.8 | element 6, asphere |
| 13 | 7.775 | 3.446505 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0.590804 | -3.95356E-04 | -1.87359E-05 |
| 2 | 0.902179 | -6.68247E-04 | -4.35238E-05 |
| 3 | 0.0786019 | 1.00348E-04 | 5.36889E-06 |
| 4 | 90 | 2.36995E-03 | -5.00552E-05 |
| 5 | -5.90637 | -5.74098E-04 | 1.24577E-04 |
| 6 | 0.711639 | -6.13172E-03 | 2.01076E-04 |
| 8 | 9.12926 | 5.29083E-03 | -8.33091E-04 |
| 9 | 90.0002 | 6.28003E-03 | -7.33225E-04 |
| 10 | 1.72371 | -2.97948E-04 | -2.54947E-06 |
| 11 | -66.6245 | -1.60347E-03 | 1.06542E-04 |
| 12 | -3.7109 | -1.38172E-03 | 1.02692E-04 |
| 13 | 1.93714 | -3.41454E-03 | 1.0524E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15 | mm | 0.06 | printed | lens table of Lens table 12 in text.md |
| bf | paraxial focus from the last surface of the table |  | 3.45 | mm | 0.0138 | printed | lens table of Lens table 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
