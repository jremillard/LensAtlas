# Miniature camera lens, 6 elements, 7.5 mm, f/2.88

- lens: US9918003B2/lens-table-2
- source: US9918003B2
- example: Lens table 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.5
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by CANON KABUSHIKI KAISHA from the patent "Control apparatus, image pickup
apparatus, image pickup system, lens apparatus, control method, and non-transitory computer-readable
storage medium". It has 6 elements and 12 aspheric surfaces. The focal length is 7.5 mm at f/2.88.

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
| 1 | 6.194 | 1.3 | 1.62041 / 60.3 | element 1, asphere |
| 2 | 2.2 | 2.67 | air | asphere |
| 3 | 6.346 | 1.4 | 1.5924 / 68.3 | element 2, asphere |
| 4 | -26.449 | 0.5 | air | asphere |
| 5 | -41.518 | 0.8 | 1.80518 / 25.4 | element 3, asphere |
| 6 | 14.348 | 0.1 | air | asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 4.979 | 1.2 | 1.64 / 60.1 | element 4, asphere |
| 9 | -7.878 | 3.48 | air | asphere |
| 10 | -7.653 | 1.8 | 1.5924 / 68.3 | element 5, asphere |
| 11 | -7.611 | 0.5 | air | asphere |
| 12 | -12.407 | 1 | 1.84666 / 23.8 | element 6, asphere |
| 13 | 52.342 | 3.06453 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -5.86699 | -8.96118E-04 | 1.23087E-06 |
| 2 | -1.11462 | 5.18382E-03 | 7.47793E-04 |
| 3 | 2.23083 | 2.29189E-03 | 9.11689E-05 |
| 4 | 39.8608 | -1.07969E-03 | -1.03444E-04 |
| 5 | -26.6134 | 2.91291E-04 | -5.80559E-04 |
| 6 | 32.5993 | 1.05064E-03 | -3.8985E-04 |
| 8 | -3.31035 | 9.36039E-04 | 4.4806E-05 |
| 9 | 1.6217 | -1.30807E-04 | 1.97962E-04 |
| 10 | -18.4308 | -9.71624E-03 | 5.68105E-04 |
| 11 | -28.878 | -1.0157E-02 | 1.38466E-04 |
| 12 | -90 | -1.4773E-02 | -1.20913E-05 |
| 13 | -54.2659 | -8.67083E-03 | 3.90008E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.5 | mm | 0.051 | printed | lens table of Lens table 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 3.06 | mm | 0.0122 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
