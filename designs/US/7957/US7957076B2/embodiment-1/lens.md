# Camera lens, 2 elements, 2.53 mm, f/2.85

- lens: US7957076B2/embodiment-1
- source: US7957076B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.53
- f_number: 2.85
- half_field_deg: 29.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for taking image".
It has 2 elements and 4 aspheric surfaces. The focal length is 2.53 mm at f/2.85, with a half field
of 29.4 degrees.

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
- Half field: 29.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.11 | air | stop |
| 2 | 0.8987 | 0.704 | 1.543 / 56.5 | element 1, asphere |
| 3 | 1.44133 | 0.715 | air | asphere |
| 4 | 1.85616 | 0.481 | 1.543 / 56.5 | element 2, asphere |
| 5 | 2.37015 | 0.28 | air | asphere |
| 6 | infinity | 0.3 | 1.517 / 64.2 |  |
| 7 | infinity | 0.05 | air |  |
| 8 | infinity | 0.4 | 1.517 / 64.2 |  |
| 9 | infinity | 0.079 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -7.52636 | 1.22824E+00 | -2.81958E+00 | 6.25942E+00 | -6.20435E+00 | 8.16578E-01 |
| 3 | -3.77899 | 4.44061E-01 | 5.82121E-01 | -2.33373E+00 | 2.07083E+01 | -3.96052E+01 |
| 4 | -4.35047 | -1.62067E-01 | 2.07084E-01 | -5.18754E-01 | 3.82492E-01 | -8.12593E-02 |
| 5 | -5.50963 | -2.71647E-02 | -3.513E-02 | -1.04913E-01 | 7.2717E-02 | -1.85814E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.53 | mm | 0.0101 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.02 | mm | 0.0242 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 11.85 | mm | 0.0948 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
