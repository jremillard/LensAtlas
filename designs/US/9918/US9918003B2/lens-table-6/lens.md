# Miniature camera lens, 6 elements, 7.5 mm, f/2.88

- lens: US9918003B2/lens-table-6
- source: US9918003B2
- example: Lens table 6, in text.md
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
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.207 | 1.3 | 1.72916 / 54.7 | element 1, asphere |
| 2 | 4 | 1.95 | air | asphere |
| 3 | 7.876 | 1.4 | 1.5924 / 68.3 | element 2, asphere |
| 4 | 4.755 | 0.97 | air | asphere |
| 5 | infinity | 0.2 | air | stop |
| 6 | 11.962 | 0.8 | 1.80518 / 25.4 | element 3, asphere |
| 7 | 5.782 | 0.2 | air | asphere |
| 8 | 7.462 | 1.2 | 1.64 / 60.1 | element 4, asphere |
| 9 | -5.083 | 1.35 | air | asphere |
| 10 | 4.011 | 1.8 | 1.5924 / 68.3 | element 5, asphere |
| 11 | 7.357 | 1.28 | air | asphere |
| 12 | 12.505 | 1 | 1.84666 / 23.8 | element 6, asphere |
| 13 | 5.927 | 4.543977 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -4.55173 | 1.04524E-03 | 5.22673E-05 |
| 2 | 1.07655 | -2.68944E-03 | 1.7636E-04 |
| 3 | -5.98889 | -7.72514E-03 | 4.93606E-04 |
| 4 | -6.75596 | -4.98007E-03 | 5.07961E-04 |
| 6 | -78.9069 | -2.6985E-03 | 3.52609E-04 |
| 7 | -22.7576 | 1.42455E-03 | -1.01831E-05 |
| 8 | -33.3768 | 4.50455E-03 | -2.18686E-04 |
| 9 | -0.0268795 | -2.95824E-04 | 1.05748E-04 |
| 10 | -2.20833 | 3.37019E-03 | 3.11853E-05 |
| 11 | 1.71227 | -4.49146E-05 | 1.17908E-04 |
| 12 | 0.570869 | -3.54385E-03 | 2.46582E-04 |
| 13 | -1.78719 | -7.83362E-04 | 3.59345E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.5 | mm | 0.051 | printed | lens table of Lens table 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 4.55 | mm | 0.0182 | printed | lens table of Lens table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
