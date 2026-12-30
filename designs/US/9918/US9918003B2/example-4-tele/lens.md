# Camera lens, 6 elements, 15 mm, f/2.88

- lens: US9918003B2/example-4-tele
- source: US9918003B2
- example: Example 4 tele, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15
- f_number: 2.88
- half_field_deg: 14.48
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Control apparatus, image pickup apparatus,
image pickup system, lens apparatus, control method, and non-transitory computer-readable storage
medium". It has 6 elements and 12 aspheric surfaces. The focal length is 15 mm at f/2.88, with a
half field of 14.48 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.48 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.268 | 1.3 | 1.62041 / 60.3 | element 1, asphere |
| 2 | -51.647 | 3.16 | air | asphere |
| 3 | 5.7 | 1.4 | 1.5924 / 68.3 | element 2, asphere |
| 4 | -12.8 | 0.6 | air | asphere |
| 5 | -9.999 | 0.8 | 1.80518 / 25.4 | element 3, asphere |
| 6 | 191.283 | 0.1 | air | asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 5.214 | 1.2 | 1.64 / 60.1 | element 4, asphere |
| 9 | 2.487 | 2.94 | air | asphere |
| 10 | 18.649 | 1.8 | 1.5924 / 68.3 | element 5, asphere |
| 11 | 26.555 | 0.5 | air | asphere |
| 12 | 8.399 | 1 | 1.84666 / 23.8 | element 6, asphere |
| 13 | 11.838 | 2.864331 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -1.92634e+001 | -2.82433e-004 | 3.81416e-006 |
| 2 | 9.00000e+001 | 3.23423e-004 | 2.68125e-006 |
| 3 | -8.60800e-001 | 2.63313e-003 | 4.15438e-005 |
| 4 | -2.86471e+001 | 8.10119e-004 | 2.03306e-006 |
| 5 | 9.11794e+000 | 5.04006e-003 | 2.54023e-004 |
| 6 | 7.38599e+001 | 2.81749e-003 | 5.63571e-004 |
| 8 | -8.57667e-001 | -3.65406e-003 | -4.84007e-004 |
| 9 | -2.26017e-001 | -3.68837e-003 | -1.37027e-003 |
| 10 | 1.65894e+001 | 2.55538e-003 | 1.45887e-005 |
| 11 | 9.21247e+000 | 2.90663e-004 | -7.09973e-006 |
| 12 | -7.20764e+000 | -1.10889e-003 | -5.90829e-005 |
| 13 | 8.94495e+000 | -3.28402e-003 | -4.17715e-005 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15 | mm | 0.06 | printed | lens table of Example 4 tele in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.87 | mm | 0.0115 | printed | lens table of Example 4 tele in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
