# Miniature camera lens, 6 elements, 5.2 mm, f/2.88

- lens: US9918003B2/example-3
- source: US9918003B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.2
- f_number: 2.88
- half_field_deg: 36.69
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by CANON KABUSHIKI KAISHA from the patent "Control apparatus, image pickup
apparatus, image pickup system, lens apparatus, control method, and non-transitory computer-readable
storage medium". It has 6 elements and 12 aspheric surfaces. The focal length is 5.2 mm at f/2.88,
with a half field of 36.69 degrees.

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
- Half field: 36.69 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -278.039 | 1.15 | 1.6968 / 55.5 | element 1, asphere |
| 2 | 6 | 2.75 | air | asphere |
| 3 | -13.838 | 1.55 | 1.5924 / 68.3 | element 2, asphere |
| 4 | -4.335 | 0.5 | air | asphere |
| 5 | 5.392 | 0.8 | 1.80518 / 25.4 | element 3, asphere |
| 6 | 3.393 | 0.43 | air | asphere |
| 7 | infinity | 1.56 | air | stop |
| 8 | -20.462 | 1.2 | 1.64 / 60.1 | element 4, asphere |
| 9 | -3.385 | 0.59 | air | asphere |
| 10 | 11.995 | 1.65 | 1.5924 / 68.3 | element 5, asphere |
| 11 | -11.271 | 1.37 | air | asphere |
| 12 | -9.279 | 1 | 1.84666 / 23.8 | element 6, asphere |
| 13 | 9.946 | 3.451054 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -15.1839 | 6.01752E-04 | 2.86999E-05 |
| 2 | 1.9651 | -3.86322E-04 | -1.66133E-05 |
| 3 | 22.761 | -8.92074E-04 | -6.83728E-04 |
| 4 | -7.29708 | -6.23057E-03 | -1.69117E-04 |
| 5 | -0.967598 | -7.6825E-03 | -2.5746E-04 |
| 6 | -4.96656 | 7.15623E-04 | 8.72707E-06 |
| 8 | -0.604476 | -1.54465E-03 | 2.57992E-04 |
| 9 | -1.00603 | -2.23851E-03 | -9.07492E-05 |
| 10 | -35.5816 | 7.39878E-05 | -4.05799E-04 |
| 11 | 3.15494 | -5.45664E-03 | 4.2781E-05 |
| 12 | -10.9737 | -4.17651E-03 | 3.0353E-04 |
| 13 | -18.9271 | 3.28962E-03 | 1.01426E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.2 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 3.45 | mm | 0.0138 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
