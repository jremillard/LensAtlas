# Miniature camera lens, 5 elements, 5.65 mm

- lens: US8269878B2/example-1
- source: US8269878B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.65
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 5 elements and 9 aspheric surfaces. The focal length
is 5.65 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4 | air | stop |
| 2 | 2.215 | 1.03 | 1.5447 / 56.2 | element 1 |
| 3 | -586.653 | 0.05 | air | asphere |
| 4 | 4.656 | 0.4 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.296 | 0.88 | air | asphere |
| 6 | -8.258 | 0.52 | 1.632 / 23.4 | element 3, asphere |
| 7 | -14.435 | 0.1 | air | asphere |
| 8 | -7.418 | 1.48 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -1.387 | 0.41 | air | asphere |
| 10 | -10.485 | 0.5 | 1.5447 / 56.2 | element 5, asphere |
| 11 | 1.79 | 0.6 | air | asphere |
| 12 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.793854 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 30 | 5.8273E-03 | 1.8979E-03 | 7.5933E-04 | -1.3931E-04 | -4.6432E-04 | 5.7197E-05 | -2.097E-06 |
| 4 | 6.3662 | -4.0425E-02 | 1.7426E-02 | -7.2085E-03 | 2.907E-03 | -1.1301E-03 | -6.4825E-05 | 0 |
| 5 | -4.2466 | 3.3662E-03 | 1.744E-02 | -9.1768E-03 | 7.104E-03 | -1.4212E-03 | 1.1035E-05 | 0 |
| 6 | 32.082 | -4.8243E-02 | -1.0597E-02 | 5.3627E-03 | 3.0361E-04 | 7.7117E-04 | 7.6282E-05 | 0 |
| 7 | 30 | -3.1204E-02 | 3.5199E-04 | 3.6759E-04 | 7.5107E-04 | 1.1709E-04 | -6.3981E-05 | 0 |
| 8 | 1.9894 | 7.6139E-03 | 3.0431E-03 | 4.3518E-05 | -1.1382E-04 | -6.514E-06 | 1.928E-06 | 0 |
| 9 | -3.9657 | -4.2077E-02 | 1.5382E-02 | -2.7107E-03 | 3.4375E-04 | -1.3909E-05 | -1.361E-06 | 0 |
| 10 | 6.1559 | -4.3651E-02 | 9.8617E-03 | -5.0206E-04 | -1.9419E-04 | 3.808E-05 | -2.042E-06 | 0 |
| 11 | -9.603 | -3.7012E-02 | 7.1814E-03 | -1.0214E-03 | 8.3677E-05 | -4.181E-06 | 1.04E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.65 | mm | 0.0226 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.79 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
