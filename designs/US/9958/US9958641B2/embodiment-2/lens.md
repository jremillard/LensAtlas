# Miniature camera lens, 4 elements, 3.049 mm, f/1

- lens: US9958641B2/embodiment-2
- source: US9958641B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.049
- f_number: 1
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 3.049 mm at
f/1, with a half field of 42.5 degrees.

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
- Half field: 42.4981 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.849837174 | 4.434 | 1.53 / 55.8 | element 1, asphere |
| 2 | 3.082824404 | 12.633 | air | asphere |
| 3 | infinity | -0.828 | air | stop |
| 4 | 5.751414794 | 4.884 | 1.565 / 58 | element 2, asphere |
| 5 | -5.564185415 | 0.05 | air | asphere |
| 6 | 6.451923165 | 2.05 | 1.565 / 58 | element 3, asphere |
| 7 | -7.729181467 | 0.078 | air | asphere |
| 8 | -5.087872701 | 2.536 | 1.661 / 20.4 | element 4, asphere |
| 9 | 18.16482235 | 0.45 | air | asphere |
| 10 | infinity | 0.85 | 1.517 / 64.13 |  |
| 11 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.2239375 | 4.110823E-05 | -2.37243E-06 | 7.277639E-08 | -9.700335E-10 |
| 2 | -0.9997749 | 2.864488E-03 | 5.856089E-05 | 9.256187E-07 | 4.529687E-07 |
| 4 | 0.009665902 | -7.339949E-04 | -4.437352E-05 | 1.371918E-06 | -1.270303E-07 |
| 5 | -2.743608 | 3.925685E-04 | -6.388903E-05 | 3.504802E-06 | -5.082157E-08 |
| 6 | -5.533981 | 3.754725E-04 | -2.271689E-04 | -9.137401E-06 | 1.212839E-06 |
| 7 | -0.6476812 | -1.64918E-03 | 6.186752E-05 | -7.840983E-06 | 5.352954E-07 |
| 8 | -9.687854 | 2.44568E-03 | -3.169853E-04 | 1.253882E-05 | -4.006837E-07 |
| 9 | 26.01692 | 1.573966E-02 | -5.828513E-04 | -1.2516E-04 | 6.362923E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.04877 | mm | 0.0122 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.923391 | mm | 0.0874 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.913076 | mm | 0.0473 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.546736 | mm | 0.0524 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.71156 | mm | 0.0457 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element4` (calculated -5.7629): patent's element focal length is at the 555
  nm reference; the printed index 1.661 is the d-line value.
