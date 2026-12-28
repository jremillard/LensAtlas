# Miniature camera lens, 4 elements, 4.888 mm, f/2.8

- lens: US8605195B2/example-1
- source: US8605195B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.888
- f_number: 2.8
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image-taking lens system,
image-taking device provided with an image-taking lens system, and portable terminal provided with
an image-taking device". It has 4 elements and 8 aspheric surfaces. The focal length is 4.888 mm at
f/2.8, with a half field of 35.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.816 | 0.689 | 1.5447 / 56.2 | element 1, asphere |
| 2 | 1124000 | 0.026 | air | asphere |
| 3 | infinity | 0.101 | air | stop |
| 4 | -25.691 | 0.588 | 1.632 / 23.4 | element 2, asphere |
| 5 | 4.111 | 0.834 | air | asphere |
| 6 | -5.771 | 1.165 | 1.5447 / 56.2 | element 3, asphere |
| 7 | -1.531 | 0.667 | air | asphere |
| 8 | -4.817 | 0.5 | 1.5447 / 56.2 | element 4, asphere |
| 9 | 2.375 | 0.484 | air | asphere |
| 10 | infinity | 0.145 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.523408 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.08379 | 1.0287E-02 | 4.0833E-03 | 3.0554E-03 | 3.6443E-03 | 0 | 0 |
| 2 | -50.001 | 5.6254E-02 | -1.8541E-02 | 6.1624E-03 | -2.909E-03 | 0 | 0 |
| 4 | 49.999 | 6.6688E-02 | -4.4421E-02 | -1.2524E-02 | 2.9366E-02 | -2.2744E-02 | 0 |
| 5 | -2.9162 | 6.7961E-02 | 3.0382E-03 | -3.7774E-02 | 4.1627E-02 | -1.3557E-02 | 0 |
| 6 | -11.58 | -2.1222E-02 | -1.9621E-02 | 1.8968E-02 | -7.5413E-03 | 1.2527E-03 | 0 |
| 7 | -4.5778 | -1.0428E-01 | 5.0051E-02 | -2.5796E-02 | 8.5558E-03 | -1.0269E-03 | 0 |
| 8 | 0.05263 | -8.9642E-02 | 2.6541E-02 | -9.755E-04 | -4.9329E-04 | 7.2438E-05 | -3.1112E-06 |
| 9 | -12.208 | -5.1175E-02 | 1.2227E-02 | -2.0305E-03 | 2.0147E-04 | -9.8778E-06 | 1.662E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.888 | mm | 0.0196 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.6 deg | 3.528 | mm | 0.0706 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
