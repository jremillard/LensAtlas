# Wide-angle lens, 6 elements, 2.03 mm, f/2.12

- lens: US10025072B2/embodiment-1
- source: US10025072B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.03
- f_number: 2.12
- half_field_deg: 52
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 2.03 mm at f/2.12, with a half field of 52 degrees.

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
- Half field: 52.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.006 | air | stop |
| 2 | 2.954 | 0.299 | 1.584 / 28.2 | element 1, asphere |
| 3 | 6.996 | 0.062 | air | asphere |
| 4 | 3.609 | 0.331 | 1.545 / 56 | element 2, asphere |
| 5 | -6.695 | -0.156 | air | asphere |
| 6 | infinity | 0.274 | air |  |
| 7 | -12.511 | 0.21 | 1.671 / 19.5 | element 3, asphere |
| 8 | 5.102 | 0.1 | air | asphere |
| 9 | -1.638 | 0.603 | 1.545 / 56 | element 4, asphere |
| 10 | -0.664 | 0.03 | air | asphere |
| 11 | -4.61 | 0.3 | 1.671 / 19.5 | element 5, asphere |
| 12 | 4.732 | 0.03 | air | asphere |
| 13 | 0.696 | 0.35 | 1.584 / 28.2 | element 6, asphere |
| 14 | 0.602 | 0.6 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.304 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.5111 | -1.5784E-01 | -3.4614E-01 | 1.1619E+00 | -5.7158E+00 | 0 | 0 | 0 |
| 3 | -81.049 | -4.1843E-01 | -1.5914E+00 | 2.1085E+00 | -5.952E+00 | 0 | 0 | 0 |
| 4 | -7.6096 | -3.1754E-01 | -4.6271E-01 | -9.3059E+00 | 3.2854E+01 | -6.5941E+01 | 0 | 0 |
| 5 | -90 | -3.9008E-01 | -4.3822E-01 | -1.8943E+00 | 1.1418E+00 | 3.4149E-01 | 0 | 0 |
| 7 | -46.162 | -1.0278E+00 | -7.6196E-01 | -5.624E+00 | 2.7497E+01 | -3.1508E+01 | 1.0863E+01 | 0 |
| 8 | -1 | -4.0936E-01 | -8.1838E-01 | 2.0873E+00 | -1.5944E+00 | 5.5749E-01 | -8.3733E-02 | 0 |
| 9 | -19.892 | -5.9598E-01 | 2.4856E+00 | -6.116E+00 | 8.5726E+00 | -6.1872E+00 | 2.1261E+00 | -2.7616E-01 |
| 10 | -1.8373 | -2.4243E-01 | 1.8352E-01 | -2.0417E-01 | 3.5809E-01 | 1.7326E-01 | -3.3936E-01 | 9.2511E-02 |
| 11 | -1 | 5.3068E-01 | -6.5932E-01 | 5.0037E-01 | -2.6431E-01 | 9.0821E-02 | -1.8692E-02 | 1.6729E-03 |
| 12 | -90 | 1.4421E-01 | -1.9745E-01 | 1.5863E-01 | -8.1182E-02 | 2.4594E-02 | -3.9872E-03 | 2.5989E-04 |
| 13 | -2.333 | -2.1208E-01 | -1.3905E-01 | 2.1909E-01 | -1.0374E-01 | 2.4351E-02 | -2.8753E-03 | 1.3453E-04 |
| 14 | -1.813 | -3.7782E-01 | 2.4068E-01 | -9.6948E-02 | 2.4123E-02 | -3.4287E-03 | 2.385E-04 | -5.6541E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.03 | mm | 0.00812 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.52 | mm | 0.0682 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.36 | mm | 0.0349 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.38 | mm | 0.043 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.68 | mm | 0.0134 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.44 | mm | 0.0275 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 20.91 | mm | 0.167 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element6` (calculated 20.475): steep thin meniscus, rounding of the printed
  radii/thickness/index alone spans 19.8 to 21.3.
