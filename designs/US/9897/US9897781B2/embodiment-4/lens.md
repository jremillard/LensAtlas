# Wide-angle lens, 7 elements, 2.542 mm, f/1.4

- lens: US9897781B2/embodiment-4
- source: US9897781B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.542
- f_number: 1.4
- half_field_deg: 89.95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 12 aspheric surfaces. The focal length is 2.542 mm at
f/1.4, with a half field of 89.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 89.9529 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 153.3564909 | 2.701 | 1.569 / 56.04 | element 1 |
| 2 | 11.71744914 | 4.25 | air |  |
| 3 | 21.04961596 | 1.651 | 1.565 / 58 | element 2, asphere |
| 4 | 4.384084545 | 5.85 | air | asphere |
| 5 | 73.08444967 | 19.822 | 1.65 / 21.4 | element 3, asphere |
| 6 | -15.93878272 | 3.954 | air | asphere |
| 7 | infinity | 0.551 | air | stop |
| 8 | 11.41188893 | 2.735 | 1.565 / 58 | element 4, asphere |
| 9 | -10.32376215 | 0.33 | air | asphere |
| 10 | 62.81882225 | 0.919 | 1.65 / 21.4 | element 5, asphere |
| 11 | 4.933400396 | 0.125 | air | asphere |
| 12 | 6.180378697 | 3.374 | 1.565 / 58 | element 6, asphere |
| 13 | 19.15970221 | 3.619 | air | asphere |
| 14 | 6.078123274 | 2.25 | 1.565 / 58 | element 7, asphere |
| 15 | -84.74711534 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 1.573 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 1.053686 | 1.85418E-05 | -6.853841E-07 | -2.997699E-09 | 4.597898E-11 | -3.811553E-13 | 2.299664E-15 |
| 4 | -0.7140615 | -5.16815E-04 | -1.858787E-06 | -2.79562E-08 | -1.099842E-09 | -5.369989E-12 | -9.457713E-14 |
| 5 | -50 | -9.950603E-05 | 7.125927E-07 | 4.261462E-08 | -1.123128E-09 | -5.791488E-13 | 5.072425E-14 |
| 6 | -13.36359 | -1.480304E-04 | 5.221857E-06 | -8.495007E-08 | -6.354748E-10 | 3.080068E-11 | -3.022796E-20 |
| 8 | 0.6501926 | 4.64225E-04 | 7.542475E-06 | -1.716285E-07 | 8.499241E-10 | -3.352676E-17 | -3.07504E-20 |
| 9 | 1.940566 | 8.559678E-04 | -2.31339E-07 | 3.271241E-07 | -9.004556E-09 | -3.256601E-17 | -3.058193E-20 |
| 10 | -50 | -2.33153E-03 | 3.046492E-05 | 1.81248E-06 | -6.342103E-08 | -3.055759E-17 | -3.12374E-20 |
| 11 | -1.906458 | -8.457613E-04 | 2.260404E-05 | 1.441436E-06 | -4.31262E-08 | -3.306351E-17 | -3.27069E-20 |
| 12 | -1.051345 | -2.360056E-04 | 3.147672E-05 | -5.136061E-07 | 3.897731E-09 | -3.233877E-17 | -2.696207E-20 |
| 13 | -44.71464 | -1.194422E-03 | 6.542294E-05 | 3.297393E-07 | -8.861264E-09 | -3.028082E-17 | -6.507101E-20 |
| 14 | -1.051531 | -4.688312E-04 | 2.438159E-06 | -6.380285E-07 | -1.713285E-08 | -3.277482E-17 | -3.610678E-20 |
| 15 | -50 | 1.519997E-03 | -5.932292E-05 | -7.709145E-07 | 2.157791E-08 | -9.086728E-11 | -3.445205E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5422 | mm | 0.0102 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -22.386 | mm | 0.179 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.133 | mm | 0.0811 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 21.894 | mm | 0.175 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.019 | mm | 0.0802 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.22 | mm | 0.0658 | printed | TABLE-US-00011 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 14.713 | mm | 0.118 | printed | TABLE-US-00011 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 10.097 | mm | 0.0808 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -8.28855): patent's element focal length is at the 555
  nm reference; the printed index 1.65 is the d-line value.
