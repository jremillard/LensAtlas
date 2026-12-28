# Wide-angle lens, 4 elements, 1.48 mm, f/2.45

- lens: US9798105B2/embodiment-8
- source: US9798105B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.48
- f_number: 2.45
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 1.48 mm at f/2.45, with a half field of 65 degrees.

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
- Half field: 65.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.582 | 1.49 | 1.544 / 56 | element 1, asphere |
| 2 | 3.16 | 1.527 | air | asphere |
| 3 | 5.714 | 1.65 | 1.66 / 20.4 | element 2, asphere |
| 4 | 4.528 | 0.194 | air | asphere |
| 5 | infinity | 0.051 | air | stop |
| 6 | 1.55 | 1.43 | 1.544 / 56 | element 3, asphere |
| 7 | -0.958 | 0.136 | air | asphere |
| 8 | -8.122 | 0.66 | 1.634 / 23.8 | element 4, asphere |
| 9 | 1.619 | 0.2 | air | asphere |
| 10 | infinity | 0.42 | 1.517 / 64.2 |  |
| 11 | infinity | 0.2 | air |  |
| 12 | infinity | 0.6 | 1.517 / 64.2 |  |
| 13 | infinity | 0.531 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -17.615 | 7.1822E-03 | -4.019E-04 | 1.1968E-05 | -1.701E-07 |
| 2 | -17.761 | 1.1749E-01 | -3.3939E-02 | 1.3192E-02 | 0 |
| 3 | 6.0782 | -4.2216E-02 | 8.4955E-03 | -3.6409E-03 | 3.8131E-04 |
| 4 | 33.633 | -1.8851E-01 | 7.235E-02 | 9.32E-02 | -3.8437E-01 |
| 6 | -4.756 | -4.5065E-02 | 3.0156E-02 | -1.3613E-01 | 0 |
| 7 | -1.4703 | 6.0007E-02 | -1.377E-01 | 4.5753E-02 | -2.4734E-02 |
| 8 | 50 | -1.6626E-01 | 1.944E-01 | -3.4025E-01 | 1.844E-01 |
| 9 | -11.659 | -7.1539E-02 | 4.9359E-02 | -3.5029E-02 | 1.1451E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.48 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.86 | mm | 0.0229 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -73.9 | mm | 0.591 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.36 | mm | 0.0109 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.07 | mm | 0.0166 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
