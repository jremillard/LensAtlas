# Camera lens, 6 elements, 15 mm, f/2.88

- lens: US9918003B2/lens-table-4
- source: US9918003B2
- example: Lens table 4, in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15
- f_number: 2.88
- half_field_deg: 20.26
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Control apparatus, image pickup apparatus,
image pickup system, lens apparatus, control method, and non-transitory computer-readable storage
medium". It has 6 elements and 12 aspheric surfaces. The focal length is 15 mm at f/2.88, with a
half field of 20.26 degrees.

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
- Half field: 20.26 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.807 | 1.3 | 1.62041 / 60.3 | element 1, asphere |
| 2 | -41.677 | 2.67 | air | asphere |
| 3 | 8.27 | 1.4 | 1.5924 / 68.3 | element 2, asphere |
| 4 | -7.91 | 0.5 | air | asphere |
| 5 | -9.885 | 0.8 | 1.80518 / 25.4 | element 3, asphere |
| 6 | -54.358 | 0.1 | air | asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 5.124 | 1.2 | 1.64 / 60.1 | element 4, asphere |
| 9 | 2.412 | 3.48 | air | asphere |
| 10 | 10.272 | 1.8 | 1.5924 / 68.3 | element 5, asphere |
| 11 | 16.743 | 0.5 | air | asphere |
| 12 | 9.281 | 1 | 1.84666 / 23.8 | element 6, asphere |
| 13 | 10.176 | 3.062525 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -90 | 3.25623E-05 | 1.37046E-05 |
| 2 | 65.4916 | 9.61894E-04 | 1.97095E-05 |
| 3 | -0.520341 | 2.82359E-03 | 1.62204E-05 |
| 4 | -10.7451 | 1.3561E-03 | -1.75272E-05 |
| 5 | 9.36306 | 3.65867E-03 | 3.57432E-04 |
| 6 | -16.9149 | 1.12483E-03 | 6.25155E-04 |
| 8 | -0.638373 | -3.54965E-03 | 1.25622E-06 |
| 9 | -0.928207 | -1.83232E-03 | -1.5822E-04 |
| 10 | 0.603894 | 1.13103E-03 | 4.35985E-05 |
| 11 | -8.36796 | 9.48431E-04 | -5.05453E-05 |
| 12 | -2.24043 | -9.07528E-04 | 9.61281E-07 |
| 13 | 6.10242 | -2.6001E-03 | 1.92825E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15 | mm | 0.06 | printed | lens table of Lens table 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 3.06 | mm | 0.0122 | printed | lens table of Lens table 4 in text.md |
| ih | image height of the chief ray, magnitude | 20.26 deg | 3.88 | mm | 0.0776 | printed | lens table of Lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
