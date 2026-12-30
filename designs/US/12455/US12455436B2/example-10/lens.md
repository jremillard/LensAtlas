# Wide-angle lens, 4 elements, 0.354 mm, f/2.12

- lens: US12455436B2/example-10
- source: US12455436B2
- example: Example 10, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.354
- f_number: 2.12
- half_field_deg: 54.99
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus". It has 4 elements and 4 aspheric surfaces. The focal length is 0.354 mm at f/2.12, with
a half field of 54.99 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0655 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.989 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.6586 | 0.086 | 1.51 / 57.5 | element 1, asphere |
| 2 | infinity | 0.2 | 1.51 / 62.6 |  |
| 3 | infinity | 0.1 | 1.51 / 49.8 | element 2 |
| 4 | 0.2155 | 0.113 | air | asphere |
| 5 | 0.1879 | 0.131 | 1.51 / 49.8 | element 3, asphere |
| 6 | infinity | 0.335 | 1.51 / 62.6 |  |
| 7 | infinity | 0.211 | 1.51 / 62.6 |  |
| 8 | infinity | 0.231 | 1.51 / 49.8 | element 4 |
| 9 | -0.2844 | 0.131 | air | asphere |
| 10 | infinity | 0.3 | 1.51 / 62.6 |  |
| 11 | infinity | 0.07989 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.17621E+00 | -5.77792E+00 | 1.03676E+01 | 1.32289E+01 | -8.17297E+01 | 1.35036E+02 |
| 4 | -3.65468 | -8.49863E+00 | -2.16459E+01 | 6.5777E+02 | -3.6164E+03 | 6.94505E+03 | 0 |
| 5 | -1.01029 | -1.7361E+01 | 1.22784E+02 | -2.89819E+03 | 2.82509E+04 | -7.258E+04 | 0 |
| 9 | -18.5233 | -5.79919E+01 | 2.9202E+03 | -9.18811E+04 | 1.75487E+06 | -1.81316E+07 | 7.68079E+07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.354 | mm | 0.006 | printed | lens table of Example 10 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.08 | mm | 0.006 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
