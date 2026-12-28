# Wide-angle lens, 4 elements, 1.9 mm, f/2.7

- lens: US9798105B2/embodiment-3
- source: US9798105B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.9
- f_number: 2.7
- half_field_deg: 68
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 1.9 mm at f/2.7, with a half field of 68 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.704 | 2.348 | 1.514 / 56.8 | element 1, asphere |
| 2 | 6.137 | 4.354 | air | asphere |
| 3 | 8.051 | 2.2 | 1.66 / 20.4 | element 2, asphere |
| 4 | 5.369 | 0.084 | air | asphere |
| 5 | infinity | 0.219 | air | stop |
| 6 | 1.718 | 1.123 | 1.53 / 55.8 | element 3, asphere |
| 7 | -1.248 | 0.178 | air | asphere |
| 8 | -17.452 | 0.382 | 1.65 / 21.4 | element 4, asphere |
| 9 | 1.541 | 0.4 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.25 | air |  |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 1.712 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -9.7118 | 1.0433E-03 | -2.109E-05 | 2.3183E-07 | -1.1326E-09 |
| 2 | -17.32 | 1.8314E-02 | -1.5539E-03 | 1.5996E-04 | 0 |
| 3 | -1 | -2.0877E-02 | -1.6524E-04 | 2.9365E-04 | -2.6867E-06 |
| 4 | 31.087 | -1.2523E-01 | 6.8251E-02 | -3.23E-02 | -1.1006E-02 |
| 6 | -2.6127 | -7.8151E-02 | 3.9541E-02 | -5.2084E-02 | 0 |
| 7 | -1.7832 | 4.4482E-02 | -1.477E-01 | 9.8461E-02 | -3.9124E-02 |
| 8 | 1.914 | -1.3377E-01 | 4.5182E-02 | -1.2537E-02 | 9.8031E-03 |
| 9 | -7.2133 | -2.8894E-02 | 4.3109E-02 | -1.7424E-02 | 2.8158E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.9 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.83 | mm | 0.0386 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -36.24 | mm | 0.29 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.57 | mm | 0.0126 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.16 | mm | 0.0173 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
