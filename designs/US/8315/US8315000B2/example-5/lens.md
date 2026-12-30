# Optical disc lens or collimator, 4 elements, 4.76 mm, f/2.47

- lens: US8315000B2/example-5
- source: US8315000B2
- example: Example 5, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.76
- f_number: 2.47
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Konica Minolta Opto, Inc. from the patent "Image pickup lens,
image pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal
length is 4.76 mm at f/2.47.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 5.194 | 1.36 | 1.6935 / 53.2 | element 1, asphere |
| 3 | -2.879 | 0.08 | air | asphere |
| 4 | 217.35 | 0.48 | 1.80518 / 25.4 | element 2, asphere |
| 5 | 3.208 | 0.86 | air | asphere |
| 6 | -2.757 | 1.22 | 1.53175 / 56 | element 3, asphere |
| 7 | -1.492 | 0.05 | air | asphere |
| 8 | 3.542 | 1.1 | 1.53175 / 56 | element 4, asphere |
| 9 | 1.418 | 1 | air | asphere |
| 10 | infinity | 0.1 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -5.35382 | -1.41346E-02 | -4.70483E-03 | -3.90833E-03 | 5.47657E-04 | 0 |
| 3 | 1.18247 | 5.28755E-04 | 6.94128E-04 | -8.81405E-04 | 1.0088E-05 | 0 |
| 4 | 20 | -1.61414E-02 | 1.01202E-02 | -2.7252E-04 | -1.51E-04 | 0 |
| 5 | -2.64432 | -6.36371E-03 | 7.19814E-03 | -1.00402E-03 | 1.60688E-04 | 0 |
| 6 | 0.52335 | 2.80399E-02 | -2.15421E-02 | 7.52234E-03 | -1.26765E-03 | 0 |
| 7 | -1.55942 | -4.15677E-03 | -2.53439E-03 | 4.1343E-05 | -9.9591E-05 | 4.8514E-05 |
| 8 | -15.8949 | -3.13455E-02 | 7.71821E-03 | -1.19952E-03 | 1.15066E-04 | -4.999E-06 |
| 9 | -4.63267 | -2.50502E-02 | 4.82416E-03 | -6.46363E-04 | 4.5685E-05 | -1.354E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.76 | mm | 0.019 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.59 | mm | 0.0079 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
