# Wide-angle lens, 7 elements, 4.461 mm, f/1.8

- lens: US12560782B2/embodiment-4
- source: US12560782B2
- example: Embodiment 4, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.461
- f_number: 1.8
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 7 elements and 6 aspheric surfaces. The focal length is 4.461 mm at f/1.8, with a half field of
50 degrees.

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
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.3708 | 0.6 | 1.777 / 49.6 | element 1 |
| 2 | 4.5113 | 5.114 | air |  |
| 3 | -3.5483 | 1.6447 | 1.877 / 31.1 | element 2, asphere |
| 4 | -7.1741 | 0.2664 | air | asphere |
| 5 | 6.9348 | 2.0886 | 1.713 / 27.7 | element 3, asphere |
| 6 | -30.01 | 0.6818 | air | asphere |
| 7 | -19.4052 | 0.8931 | 1.542 / 69 | element 4 |
| 8 | -10.7718 | 0 | air |  |
| 9 | infinity | 0.3 | air | stop |
| 10 | 8.5417 | 3.1464 | 1.607 / 58 | element 5 |
| 11 | -4.2751 | 0.6 | 1.749 / 25.7 | element 6 |
| 12 | 7.7675 | 0.1006 | air |  |
| 13 | 10.2983 | 1.4257 | 1.735 / 47.1 | element 7, asphere |
| 14 | -10.5262 | 2.7218 | air | asphere |
| 15 | infinity | 0.4 | 1.519 / 64.2 |  |
| 16 | infinity | 0.55 | air |  |
| 17 | infinity | 0.4 | 1.519 / 64.2 |  |
| 18 | infinity | 3.5669 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.41513 | 2.91518E-03 | -1.23618E-04 | 1.81365E-06 | -5.62274E-08 |
| 4 | -2.61666 | 2.47729E-03 | -2.08587E-05 | -1.19453E-06 | 0 |
| 5 | -0.277108 | -6.87241E-05 | 2.69573E-05 | -3.27656E-07 | 0 |
| 6 | -53.7751 | -1.06289E-04 | 5.39755E-05 | -8.91816E-07 | 0 |
| 13 | 0 | 4.31147E-04 | 2.95271E-05 | 1.79876E-07 | 0 |
| 14 | 0 | 1.10599E-03 | 3.56385E-05 | 1.74588E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.461 | mm | 0.0178 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.2002 | mm | 0.0656 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.1548 | mm | 0.0812 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.092 | mm | 0.0647 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 43.1035 | mm | 0.345 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.1727 | mm | 0.0414 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.606 | mm | 0.0288 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 7.2968 | mm | 0.0584 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 7.6387 | mm | 0.0306 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.0 deg | 3.625 | mm | 0.0725 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih` (calculated 3.82506): the printed height may be that of the image sensor,
  or a rounded field angle.
