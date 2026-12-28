# Wide-angle lens, 7 elements, 2.618 mm, f/1.4

- lens: US9989738B2/embodiment-7
- source: US9989738B2
- example: Embodiment 7, TABLE-US-00023 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.618
- f_number: 1.4
- half_field_deg: 86.77
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 8 aspheric surfaces. The focal length is 2.618 mm at f/1.4,
with a half field of 86.77 degrees.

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
- Half field: 86.7696 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 178.973353 | 3.102 | 1.497 / 81.61 | element 1 |
| 2 | 13.539109 | 6.903 | air |  |
| 3 | 60.02295633 | 2.935 | 1.565 / 58 | element 2, asphere |
| 4 | 3.922568102 | 6.198 | air | asphere |
| 5 | 9.255788996 | 13.637 | 1.65 / 21.4 | element 3, asphere |
| 6 | 13.27777779 | 0.914 | air | asphere |
| 7 | infinity | -0.331 | air | stop |
| 8 | 5.837873031 | 5.026 | 1.565 / 58 | element 4, asphere |
| 9 | -4.586563484 | 0.05 | air | asphere |
| 10 | 29.98386361 | 1.165 | 1.65 / 21.4 | element 5, asphere |
| 11 | 4.207391885 | 1.494 | air | asphere |
| 12 | 18.97813447 | 3.623 | 1.723 / 37.994 | element 6 |
| 13 | -10.16844436 | 0.239 | air |  |
| 14 | 13.72691302 | 3.014 | 2.001 / 29.13 | element 7 |
| 15 | 18.70224966 | 1 | air |  |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.742 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -42.32538 | 2.420542E-05 | -2.887635E-07 | 1.530611E-09 | -6.097639E-12 |
| 4 | -0.8375439 | -7.973452E-04 | -2.10662E-07 | 2.324071E-08 | -8.927645E-10 |
| 5 | -1.6759 | 4.679376E-05 | 6.231201E-08 | 3.463774E-08 | -2.921895E-10 |
| 6 | -14.64096 | -3.025113E-04 | 1.216878E-04 | -7.306924E-06 | 4.66575E-07 |
| 8 | -7.948852 | 2.717067E-03 | -2.466672E-04 | 1.759694E-05 | -8.571144E-07 |
| 9 | -6.17716 | -2.808961E-03 | -9.010517E-06 | 4.266835E-06 | -2.548929E-07 |
| 10 | 7.652971 | -5.060586E-03 | 1.091951E-04 | -5.391137E-06 | 5.402308E-08 |
| 11 | -6.432374 | 1.625454E-04 | -1.573858E-05 | 2.240047E-06 | -5.127869E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.6175 | mm | 0.0105 | printed | TABLE-US-00023 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -29.59 | mm | 0.237 | printed | TABLE-US-00023 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.548 | mm | 0.0604 | printed | TABLE-US-00023 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.902 | mm | 0.159 | printed | TABLE-US-00023 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.489 | mm | 0.0439 | printed | TABLE-US-00023 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.603 | mm | 0.0608 | printed | TABLE-US-00023 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.612 | mm | 0.0769 | printed | TABLE-US-00023 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 39.289 | mm | 0.314 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element3` (calculated 20.1265), `f_element5` (calculated -7.66595): element
  focal lengths are computed at the 555 nm reference wavelength, the printed indices are d-line
  values (about 1% difference for high-dispersion material).
