# Miniature camera lens, 5 elements, 5.73 mm

- lens: US8269878B2/example-2
- source: US8269878B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.73
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 5 elements and 9 aspheric surfaces. The focal length
is 5.73 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.39 | air | stop |
| 2 | 2.31 | 1.04 | 1.5447 / 56.2 | element 1 |
| 3 | -21.818 | 0.05 | air | asphere |
| 4 | 7.361 | 0.4 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.718 | 0.74 | air | asphere |
| 6 | -8.295 | 0.89 | 1.5447 / 56 | element 3, asphere |
| 7 | -10.387 | 0.09 | air | asphere |
| 8 | -15.009 | 1.19 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -2.234 | 0.9 | air | asphere |
| 10 | -4.038 | 0.51 | 1.5447 / 56.2 | element 5, asphere |
| 11 | 3.829 | 0.6 | air | asphere |
| 12 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.360032 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -31 | 1.6876E-02 | -1.6928E-03 | 1.4951E-04 | -2.8576E-05 | -2.3762E-04 | -6.279E-06 |
| 4 | 13.738 | -1.6775E-02 | 1.3255E-02 | -8.0227E-03 | 2.8381E-03 | -1.3054E-03 | 9.173E-05 |
| 5 | -4.6991 | 1.6472E-03 | 2.0755E-02 | -8.002E-03 | 4.932E-03 | -2.0503E-03 | 3.3114E-04 |
| 6 | 27.805 | -1.1426E-02 | -1.3054E-03 | 5.2349E-03 | -1.0253E-03 | -7.5642E-05 | 1.39E-04 |
| 7 | 29 | -9.5828E-03 | -1.0667E-03 | -1.7348E-04 | -3.2525E-05 | -5.645E-06 | -6.95E-07 |
| 8 | 29 | -3.1257E-03 | -9.8037E-04 | -1.2892E-04 | -1.9314E-05 | -6.408E-06 | -2.879E-06 |
| 9 | -6.735 | -3.5001E-02 | 1.2792E-02 | -2.6529E-03 | 4.2193E-04 | -6.227E-06 | -3.111E-06 |
| 10 | -0.50613 | -4.2585E-02 | 1.1271E-02 | -5.6345E-04 | -1.9862E-04 | 3.8293E-05 | -1.955E-06 |
| 11 | -23.116 | -3.1591E-02 | 5.9975E-03 | -8.8137E-04 | 8.1496E-05 | -4.76E-06 | 1.11E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.73 | mm | 0.0229 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.36 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
