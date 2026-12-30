# Miniature camera lens, 4 elements, 4.73 mm, f/2.88

- lens: US7535659B2/example-4
- source: US7535659B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.73
- f_number: 2.88
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length
is 4.73 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 2.815.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.957 | 1.05 | 1.5318 / 56 | element 1, asphere |
| 2 | -2.662 | 0.18 | air | asphere |
| 3 | -4.587 | 0.64 | 1.583 / 30 | element 2, asphere |
| 4 | 2.754 | 0.48 | air | asphere |
| 5 | 5.445 | 1.36 | 1.5318 / 56 | element 3, asphere |
| 6 | -1.822 | 0.91 | air | asphere |
| 7 | -0.859 | 0.7 | 1.5318 / 56 | element 4, asphere |
| 8 | -2.18 | 0.2 | air | asphere |
| 9 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 10 | infinity | 0.299053 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.75705 | -1.3807E-02 | -4.7449E-03 | -5.8954E-03 | 0 | 0 |
| 2 | -0.32773 | 2.1174E-02 | -1.8348E-02 | -9.2797E-04 | 0 | 0 |
| 3 | -9.2297 | 0 | 0 | 0 | 0 | 0 |
| 4 | 1.7265 | -4.8532E-02 | 2.4816E-02 | -8.4062E-03 | 0 | 0 |
| 5 | -3.7962 | -3.6315E-02 | 1.7952E-02 | -1.6723E-03 | 0 | 0 |
| 6 | -3.2952 | -5.5633E-02 | 2.2733E-02 | -3.9444E-03 | 7.0793E-04 | 8.5142E-06 |
| 7 | -0.85943 | 1.6489E-01 | -2.1445E-02 | -5.5743E-04 | 1.0533E-03 | -1.6912E-04 |
| 8 | -6.5293 | 2.3376E-02 | -2.3842E-03 | -1.0895E-03 | 2.1293E-04 | -1.3396E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.73 | mm | 0.0189 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.3 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
