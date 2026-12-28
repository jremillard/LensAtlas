# Miniature camera lens, 6 elements, 3.242 mm, f/2.8

- lens: US12265204B2/embodiment-3
- source: US12265204B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.242
- f_number: 2.8
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.242 mm at f/2.8, with a half field of
39.2 degrees.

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
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.055 | air | stop in the patent, stop |
| 2 | 2.48 | 1.089 | 1.5352 / 56.09 | 1 in the patent, element 1, asphere |
| 3 | -4.38 | 0.338 | air | 2 in the patent, asphere |
| 4 | -2.105 | 0.26 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | -4.22 | 0.02 | air | 4 in the patent, asphere |
| 6 | 28.422 | 0.333 | 1.5579 / 41.29 | 5 in the patent, element 3, asphere |
| 7 | 81.435 | 0.167 | air | 6 in the patent, asphere |
| 8 | -2.541 | 0.26 | 1.6713 / 19.24 | 7 in the patent, element 4, asphere |
| 9 | -6.685 | 0.05 | air | 8 in the patent, asphere |
| 10 | 1.86 | 0.512 | 1.6068 / 27.26 | 9 in the patent, element 5, asphere |
| 11 | -2.884 | 0.133 | air | 10 in the patent, asphere |
| 12 | 1.377 | 0.346 | 1.6553 / 20.66 | 11 in the patent, element 6, asphere |
| 13 | 0.659 | 0.325 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.638 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.6296E-02 | -3.9509E-01 | 7.5393E+00 | -8.3851E+01 | 5.5108E+02 | -2.1976E+03 | 5.2069E+03 |
| 3 | 0 | -2.0253E-01 | 2.6531E-01 | -2.0171E+00 | 9.9696E+00 | -3.0998E+01 | 6.0575E+01 | -7.1382E+01 |
| 4 | 0 | -4.9035E-01 | 2.1164E+00 | -1.1488E+01 | 4.3897E+01 | -1.0998E+02 | 1.7929E+02 | -1.8204E+02 |
| 5 | 0 | 3.3316E-01 | -1.682E+00 | 4.0505E+00 | -5.826E+00 | 4.2834E+00 | -4.8289E-01 | -1.5425E+00 |
| 6 | 0 | 9.2529E-01 | -4.6646E+00 | 1.4055E+01 | -2.9266E+01 | 4.1545E+01 | -3.9349E+01 | 2.3255E+01 |
| 7 | 0 | 2.574E-01 | -3.2506E-01 | -7.948E-01 | 2.7307E+00 | -3.9971E+00 | 3.3374E+00 | -1.6148E+00 |
| 8 | 0 | -4.4489E-02 | 2.5968E+00 | -9.3378E+00 | 1.8156E+01 | -2.315E+01 | 1.9677E+01 | -1.0608E+01 |
| 9 | 0 | -4.7331E-01 | 1.9938E+00 | -4.6214E+00 | 6.6245E+00 | -6.5301E+00 | 4.4126E+00 | -1.9028E+00 |
| 10 | 0 | 2.9164E-02 | -2.9932E-01 | 4.0257E-01 | -3.2913E-01 | 1.2069E-01 | -7.5677E-03 | -6.4704E-03 |
| 11 | 0 | 7.8932E-01 | -1.6826E+00 | 2.39E+00 | -2.211E+00 | 1.3154E+00 | -5.0092E-01 | 1.1832E-01 |
| 12 | -6.8788 | -3.2347E-01 | -3.1616E-02 | 2.4282E-01 | -1.6662E-01 | 5.4994E-02 | -9.7429E-03 | 8.5668E-04 |
| 13 | -3.8451 | -2.6154E-01 | 1.9911E-01 | -1.0014E-01 | 3.1478E-02 | -5.0618E-03 | 1.6413E-05 | 1.4E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -6.7238E+03 | 3.6341E+03 |
| 3 | 4.5656E+01 | -1.192E+01 |
| 4 | 1.0359E+02 | -2.4996E+01 |
| 5 | 1.0113E+00 | -1.9487E-01 |
| 6 | -7.5562E+00 | 1.0041E+00 |
| 7 | 4.0978E-01 | -3.9356E-02 |
| 8 | 3.2648E+00 | -4.3707E-01 |
| 9 | 4.6512E-01 | -4.8958E-02 |
| 10 | 1.6418E-03 | -1.2512E-04 |
| 11 | -1.5815E-02 | 9.1491E-04 |
| 12 | -2.3397E-05 | -9.7164E-07 |
| 13 | -2.183E-05 | 1.1021E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.242 | mm | 0.013 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.132 | mm | 0.0251 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.58 | mm | 0.0526 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 78.077 | mm | 0.625 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.265 | mm | 0.0501 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.942 | mm | 0.0155 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.383 | mm | 0.0191 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.2 deg | 2.671 | mm | 0.0534 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 2.40325): the printed height is that without distortion.
