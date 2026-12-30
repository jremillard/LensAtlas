# Miniature camera lens, 6 elements, 5.2 mm, f/2.88

- lens: US9918003B2/example-1
- source: US9918003B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.2
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by CANON KABUSHIKI KAISHA from the patent "Control apparatus, image pickup
apparatus, image pickup system, lens apparatus, control method, and non-transitory computer-readable
storage medium". It has 6 elements and 12 aspheric surfaces. The focal length is 5.2 mm at f/2.88.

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
| 1 | 40.382 | 1.3 | 1.62041 / 60.3 | element 1, asphere |
| 2 | 2.411 | 2.67 | air | asphere |
| 3 | 6.203 | 1.4 | 1.5924 / 68.3 | element 2, asphere |
| 4 | -11.433 | 0.5 | air | asphere |
| 5 | -62.116 | 0.8 | 1.80518 / 25.4 | element 3, asphere |
| 6 | 15.255 | 0.1 | air | asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 6.018 | 1.2 | 1.64 / 60.1 | element 4, asphere |
| 9 | -12.756 | 3.48 | air | asphere |
| 10 | 9.928 | 1.8 | 1.5924 / 68.3 | element 5, asphere |
| 11 | -11.658 | 0.5 | air | asphere |
| 12 | -28.136 | 1 | 1.84666 / 23.8 | element 6, asphere |
| 13 | 8.934 | 3.061437 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -86.1567 | -9.2223E-04 | 4.19663E-05 |
| 2 | -0.930223 | 7.19408E-03 | 6.36185E-04 |
| 3 | 3.54414 | 2.81499E-03 | 2.34019E-04 |
| 4 | -3.53906 | 1.43935E-03 | 1.07092E-04 |
| 5 | 3.15676 | 1.79932E-03 | -9.65503E-04 |
| 6 | 49.6423 | 1.09416E-03 | -7.97966E-04 |
| 8 | -3.06847 | -1.5133E-04 | 3.84651E-04 |
| 9 | 9.75797 | -3.28928E-04 | 5.50566E-04 |
| 10 | -11.0481 | 2.90917E-04 | 5.26599E-04 |
| 11 | 17.265 | -4.08824E-03 | 9.11055E-04 |
| 12 | -73.5482 | -1.54275E-02 | 3.85072E-04 |
| 13 | 7.43385 | -1.07701E-02 | 4.92519E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.2 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 3.06 | mm | 0.0122 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
