# Miniature camera lens, 5 elements, 7.01 mm, f/2.85

- lens: US9864171B2/embodiment-9
- source: US9864171B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.01
- f_number: 2.85
- half_field_deg: 22.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 7.01 mm at f/2.85, with a half field of 22.8 degrees.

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
- Half field: 22.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6 | air | stop |
| 2 | 1.555 | 0.789 | 1.544 / 55.9 | element 1, asphere |
| 3 | 16.915 | 0.208 | air | asphere |
| 4 | 7.313 | 0.22 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.179 | 0.464 | air | asphere |
| 6 | 7.17 | 0.23 | 1.639 / 23.5 | element 3, asphere |
| 7 | 6.611 | 1.855 | air | asphere |
| 8 | -5.487 | 0.32 | 1.544 / 55.9 | element 4, asphere |
| 9 | 4.448 | 0.091 | air | asphere |
| 10 | 31.984 | 0.883 | 1.639 / 23.5 | element 5, asphere |
| 11 | -12.517 | -0.4 | air | asphere |
| 12 | infinity | 0.7 | air |  |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.428 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.14505 | 1.0057E-03 | 1.3293E-03 | 1.9414E-02 | -2.0869E-02 | 8.6279E-03 | 0 | 0 |
| 3 | -1.5591 | -7.5259E-02 | 2.1763E-01 | -2.263E-01 | 1.0109E-01 | 2.7943E-03 | -1.1162E-02 | 0 |
| 4 | -89.991 | -2.6728E-01 | 8.9889E-01 | -1.3002E+00 | 1.0224E+00 | -3.8948E-01 | 4.1849E-02 | 0 |
| 5 | -3.4393 | -2.354E-01 | 9.8049E-01 | -1.4542E+00 | 1.2723E+00 | -4.4744E-01 | 0 | 0 |
| 6 | 29.914 | -6.4862E-02 | 8.3463E-02 | 3.342E-01 | -6.9283E-01 | 5.742E-01 | -1.8443E-01 | 0 |
| 7 | 26.868 | -1.7814E-02 | 1.1639E-01 | 3.721E-02 | -1.4604E-01 | 1.5013E-01 | -6.3372E-02 | 0 |
| 8 | 9.4431 | -1.1809E-01 | -3.3298E-02 | 4.9156E-02 | -9.4334E-03 | -3.9641E-03 | 1.2648E-03 | 1.1372E-05 |
| 9 | 0.92574 | -1.342E-01 | 4.6429E-03 | 4.3306E-02 | -3.0865E-02 | 9.9429E-03 | -1.5905E-03 | 1.018E-04 |
| 10 | 0.058963 | -8.4193E-02 | 9.3786E-02 | -4.8263E-02 | 1.3421E-02 | -2.097E-03 | 1.7473E-04 | -6.0765E-06 |
| 11 | -89.999 | -1.0384E-01 | 6.9974E-02 | -2.2543E-02 | 3.6343E-03 | -2.6902E-04 | 5.1791E-06 | 2.0026E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.01 | mm | 0.028 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.09 | mm | 0.0247 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.94 | mm | 0.0395 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -158.01 | mm | 1.26 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.46 | mm | 0.0357 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 14.19 | mm | 0.114 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
