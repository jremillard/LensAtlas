# Miniature camera lens, 4 elements, 1.96 mm, f/2.03

- lens: US9329361B1/embodiment-5
- source: US9329361B1
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.96
- f_number: 2.03
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Optical imaging lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.96 mm at f/2.03, with a half field
of 42 degrees.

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
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.041 | air | stop |
| 2 | 1.687 | 0.443 | 1.544 / 55.9 | element 1, asphere |
| 3 | -2.835 | 0.242 | air | asphere |
| 4 | -1.361 | 0.225 | 1.641 / 22.6 | element 2, asphere |
| 5 | -5.501 | 0.093 | air | asphere |
| 6 | -2.32 | 0.516 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.624 | 0.03 | air | asphere |
| 8 | 1.187 | 0.369 | 1.535 / 55.7 | element 4, asphere |
| 9 | 0.514 | 0.313 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.49 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 9.0927 | -4.254E-01 | -1.4805E+00 | 1.3207E+01 | -1.5499E+02 | 6.8126E+02 | -1.2385E+03 |
| 3 | 8.6876 | -5.1798E-01 | 7.6398E-02 | -1.2839E+00 | 6.3185E-01 | 4.8393E+00 | -9.9423E+00 |
| 4 | 2.6325 | -9.4563E-01 | 2.3547E+00 | -3.3513E-01 | 5.4777E+00 | -1.6814E+01 | 1.8969E+01 |
| 5 | -2.6193 | -3.9125E-01 | 7.4798E-01 | -6.9831E-02 | 6.6406E-02 | -1.0032E+00 | 1.141E+00 |
| 6 | 6.0082 | 7.9217E-01 | -1.7182E+00 | 1.631E+00 | 1.0176E+00 | -3.1213E+00 | 2.4333E+00 |
| 7 | -4.0458 | -3.5538E-01 | 8.5775E-01 | -1.1447E+00 | 2.1408E-01 | 1.2252E+00 | -5.7671E-01 |
| 8 | -0.57212 | -7.0994E-01 | 3.4867E-01 | 3.3745E-02 | -4.6576E-01 | 5.3921E-01 | -2.1226E-01 |
| 9 | -4.2103 | -2.5643E-01 | 1.6656E-01 | -9.3994E-02 | 2.9158E-02 | -2.1889E-03 | -9.437E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.96 | mm | 0.00784 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.01 | mm | 0.0161 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.88 | mm | 0.023 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.41 | mm | 0.0113 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.06 | mm | 0.0165 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated -2.09483): printed -2.06, the single element of the
  table gives -2.095.
