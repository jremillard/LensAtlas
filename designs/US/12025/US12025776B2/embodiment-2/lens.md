# Miniature camera lens, 5 elements, 3.537 mm, f/2.05

- lens: US12025776B2/embodiment-2
- source: US12025776B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.537
- f_number: 2.05
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.537 mm at f/2.05, with a half field
of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.29 | air | stop in the patent, stop |
| 2 | 1.294 | 0.645 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 6.406 | 0.044 | air | 2 in the patent, asphere |
| 4 | 14.313 | 0.242 | 1.6504 / 21.51 | 3 in the patent, element 2, asphere |
| 5 | 3.494 | 0.322 | air | 4 in the patent, asphere |
| 6 | 9.046 | 0.3 | 1.6504 / 21.51 | 5 in the patent, element 3, asphere |
| 7 | 7.418 | 0.307 | air | 6 in the patent, asphere |
| 8 | -5.972 | 0.743 | 1.5439 / 55.95 | 7 in the patent, element 4, asphere |
| 9 | -1.05 | 0.305 | air | 8 in the patent, asphere |
| 10 | -3.741 | 0.28 | 1.5348 / 56 | 9 in the patent, element 5, asphere |
| 11 | 1.382 | 0.5 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.272 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.085254 | -1.7166E-02 | 8.3096E-02 | -4.3054E-01 | 1.1933E+00 | -1.861E+00 | 1.4677E+00 | -4.824E-01 |
| 3 | 36.719 | -2.4794E-01 | 1.5685E-01 | 1.3829E+00 | -3.7221E+00 | 3.3204E+00 | -7.5475E-01 | -3.2945E-01 |
| 4 | 206.26 | -2.6484E-01 | 5.325E-01 | 9.5232E-01 | -4.0682E+00 | 5.0242E+00 | -2.5875E+00 | 3.8805E-01 |
| 5 | 10.279 | -7.3977E-02 | 2.4681E-01 | 1.1658E+00 | -5.779E+00 | 1.2433E+01 | -1.3734E+01 | 6.4373E+00 |
| 6 | 81.314 | -2.6328E-01 | 6.4177E-03 | 5.5669E-02 | 7.8189E-01 | -3.5448E+00 | 5.6137E+00 | -3.304E+00 |
| 7 | 29.205 | -1.9339E-01 | 6.7145E-03 | 6.1179E-02 | -3.282E-02 | 1.5287E-02 | 1.292E-02 | -1.2481E-02 |
| 8 | 0.69093 | 9.1122E-03 | -1.2183E-01 | 6.9887E-02 | 2.7627E-02 | -2.4581E-02 | 2.8051E-04 | 1.6053E-03 |
| 9 | -5.3455 | -1.6015E-01 | 2.4519E-01 | -3.7475E-01 | 3.5486E-01 | -1.7144E-01 | 4.0213E-02 | -3.6839E-03 |
| 10 | -0.84716 | -1.0076E-01 | -3.2495E-02 | 6.5509E-02 | -2.4595E-02 | 3.7446E-03 | -1.7939E-04 | -4.9258E-06 |
| 11 | -9.899 | -1.3917E-01 | 7.6866E-02 | -3.5149E-02 | 1.09E-02 | -2.1757E-03 | 2.5052E-04 | -1.2277E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.537 | mm | 0.0141 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.0 deg | 2.934 | mm | 0.0587 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
