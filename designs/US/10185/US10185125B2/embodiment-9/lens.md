# Miniature camera lens, 5 elements, 2.88 mm, f/2.25

- lens: US10185125B2/embodiment-9
- source: US10185125B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 2.25
- half_field_deg: 43.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
system, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 2.88 mm at f/2.25, with a half field of 43.1 degrees.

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
- Half field: 43.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.807 | 0.261 | 1.544 / 55.9 | element 1, asphere |
| 2 | 3.301 | 0.118 | air | asphere |
| 3 | infinity | 0.059 | air | stop |
| 4 | 3.956 | 0.442 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.791 | 0.175 | air | asphere |
| 6 | -3.641 | 0.23 | 1.66 / 20.4 | element 3, asphere |
| 7 | 6.616 | -0.049 | air | asphere |
| 8 | infinity | 0.318 | air |  |
| 9 | 64.311 | 1.044 | 1.582 / 30.2 | element 4, asphere |
| 10 | -0.618 | 0.066 | air | asphere |
| 11 | -16.088 | 0.3 | 1.584 / 28.2 | element 5, asphere |
| 12 | 0.557 | 0.6 | air | asphere |
| 13 | infinity | 0.145 | 1.517 / 64.2 |  |
| 14 | infinity | 0.281 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.87507 | -1.267E-01 | -3.8589E-01 | 1.2669E+00 | -3.9972E+00 | 5.6506E+00 | -2.7028E+00 | 0 |
| 2 | -2.8496 | -1.8431E-01 | -2.6693E-01 | 6.8168E-01 | -1.2712E+00 | 1.8121E+00 | 0 | 0 |
| 4 | -0.0000048135 | -1.4351E-01 | 2.1113E-01 | -2.081E+00 | 8.8321E+00 | -1.5399E+01 | 9.7139E+00 | 0 |
| 5 | 1.3038 | -4.2124E-01 | 6.0858E-01 | -1.2497E+00 | 2.0265E+00 | -2.1556E+00 | 0 | 0 |
| 6 | 12.09 | -1.0106E+00 | 2.3055E+00 | -4.8352E+00 | 1.0734E+01 | -1.7826E+01 | 1.0565E+01 | 0 |
| 7 | -36.637 | -7.5379E-01 | 1.6908E+00 | -2.5761E+00 | 2.9417E+00 | -2.7161E+00 | 1.1792E+00 | 0 |
| 9 | -59.003 | -1.0061E-01 | -2.3579E-01 | 9.768E-01 | -2.4889E+00 | 3.6754E+00 | -2.9079E+00 | 9.2452E-01 |
| 10 | -5.5101 | -3.9752E-01 | 9.66E-01 | -2.1655E+00 | 2.8381E+00 | -2.1138E+00 | 8.2347E-01 | -1.2746E-01 |
| 11 | -90 | -4.061E-01 | 4.5167E-01 | -1.1922E+00 | 1.8039E+00 | -1.4212E+00 | 5.6283E-01 | -8.8978E-02 |
| 12 | -5.8795 | -1.9759E-01 | 1.2443E-01 | -5.8662E-02 | 1.8851E-02 | -4.1267E-03 | 5.4799E-04 | -3.3034E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.91 | mm | 0.0553 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.08 | mm | 0.0246 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.53 | mm | 0.0282 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.06 | mm | 0.00848 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -0.92 | mm | 0.00736 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
