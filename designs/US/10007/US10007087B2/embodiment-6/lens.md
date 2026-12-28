# Miniature camera lens, 3 elements, 3.082 mm, f/1.2

- lens: US10007087B2/embodiment-6
- source: US10007087B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.082
- f_number: 1.2
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 3.082 mm at
f/1.2, with a half field of 37.5 degrees.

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
- Half field: 37.5014 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.451792631 | 6.6 | 1.661 / 20.4 | element 1, asphere |
| 2 | 1.88578579 | 0.72 | air | asphere |
| 3 | infinity | 0.199 | air | stop |
| 4 | -4.815685 | 1.97 | 1.565 / 58 | element 2, asphere |
| 5 | -2.158486799 | 0.05 | air | asphere |
| 6 | 5.88301062 | 3.617 | 1.565 / 58 | element 3, asphere |
| 7 | -2.718111194 | 0.45 | air | asphere |
| 8 | infinity | 0.85 | 1.517 / 64.13 |  |
| 9 | infinity | 1.46 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.071376 | 4.557584E-04 | -1.007855E-06 | -1.913423E-07 | 7.463069E-09 |
| 2 | -3.009289 | 7.982988E-02 | 1.876881E-02 | -1.760032E-02 | 1.401816E-02 |
| 4 | -0.1656042 | -1.933086E-02 | -6.401879E-03 | 2.776717E-03 | -4.199053E-03 |
| 5 | 0.2232099 | -8.774677E-04 | 1.097382E-03 | -1.633159E-04 | -2.868232E-06 |
| 6 | -18.46543 | 7.97992E-03 | -7.680794E-04 | 4.469766E-05 | -1.482013E-06 |
| 7 | -3.746334 | -5.107393E-03 | 1.146848E-03 | -8.935869E-05 | 2.06372E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.08184 | mm | 0.0123 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.09 | mm | 0.0487 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.44 | mm | 0.0435 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.87 | mm | 0.031 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.5014 deg | 2.5 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, distance to the image.
