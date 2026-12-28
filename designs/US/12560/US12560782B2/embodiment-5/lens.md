# Wide-angle lens, 7 elements, 4.495 mm, f/1.8

- lens: US12560782B2/embodiment-5
- source: US12560782B2
- example: Embodiment 5, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.495
- f_number: 1.8
- half_field_deg: 50.23
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 7 elements and 6 aspheric surfaces. The focal length is 4.495 mm at f/1.8, with a half field of
50.23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.1919 | 0.6 | 1.777 / 49.6 | element 1 |
| 2 | 4.4868 | 4.9686 | air |  |
| 3 | -3.5939 | 1.668 | 1.814 / 32 | element 2, asphere |
| 4 | -7.2852 | 0.1 | air | asphere |
| 5 | 7.05 | 1.9718 | 1.754 / 27.7 | element 3, asphere |
| 6 | -30.9595 | 0.6497 | air | asphere |
| 7 | -16.0765 | 1.6036 | 1.609 / 57.8 | element 4 |
| 8 | -9.0919 | 0 | air |  |
| 9 | infinity | 0.3 | air | stop |
| 10 | 8.1759 | 2.4946 | 1.628 / 55.5 | element 5 |
| 11 | -4.3502 | 0.6 | 1.769 / 25 | element 6 |
| 12 | 11.0043 | 0.8 | air |  |
| 13 | 14.0791 | 1.3776 | 1.603 / 58.6 | element 7, asphere |
| 14 | -11.6573 | 2.7218 | air | asphere |
| 15 | infinity | 0.4 | 1.519 / 64.2 |  |
| 16 | infinity | 0.55 | air |  |
| 17 | infinity | 0.4 | 1.519 / 64.2 |  |
| 18 | infinity | 3.2946 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.35785 | 2.77907E-03 | -1.34868E-04 | 2.97043E-06 | -1.21191E-07 |
| 4 | -2.56521 | 2.4262E-03 | -3.0919E-05 | -9.42852E-07 | 0 |
| 5 | -0.264203 | -6.654E-05 | 2.68557E-05 | -7.20636E-08 | 0 |
| 6 | -40.9982 | -1.23359E-04 | 5.81456E-05 | -6.31487E-07 | 0 |
| 13 | 0 | 3.10948E-04 | 2.69251E-05 | 1.21524E-06 | 0 |
| 14 | 0 | 1.251E-03 | 3.38497E-05 | 1.85444E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.495 | mm | 0.018 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.6772 | mm | 0.0614 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.9312 | mm | 0.0874 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.7917 | mm | 0.0623 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 31.6156 | mm | 0.253 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.8947 | mm | 0.0392 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.986 | mm | 0.0319 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 10.7948 | mm | 0.0864 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 7.3664 | mm | 0.0295 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.23 deg | 3.625 | mm | 0.0725 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih` (calculated 3.82472): the printed height may be that of the image sensor,
  or a rounded field angle.
