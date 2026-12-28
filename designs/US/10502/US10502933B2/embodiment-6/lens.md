# Wide-angle lens, 7 elements, 3.546 mm, f/1.6

- lens: US10502933B2/embodiment-6
- source: US10502933B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.546
- f_number: 1.6
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 3.546 mm at
f/1.6, with a half field of 100 degrees.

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
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.88430929 | 0.984 | 2.001 / 29.13 | element 1, asphere |
| 2 | 8.674788468 | 9.959 | air | asphere |
| 3 | -38.48891623 | 0.877 | 1.702 / 41.15 | element 2, asphere |
| 4 | 9.914991596 | 2.551 | air | asphere |
| 5 | 59.83784628 | 16.146 | 2.002 / 19.32 | element 3, asphere |
| 6 | -26.81847543 | 5.302 | air | asphere |
| 7 | infinity | 0.2 | air | stop |
| 8 | 26.15933327 | 2.538 | 1.497 / 81.56 | element 4, asphere |
| 9 | -12.8276443 | 0.213 | air | asphere |
| 10 | 10.42549518 | 3.825 | 1.497 / 81.56 | element 5, asphere |
| 11 | -17.20317991 | 0.249 | air | asphere |
| 12 | 160.2867233 | 0.852 | 2.002 / 19.32 | element 6, asphere |
| 13 | 8.711865252 | 2.333 | air | asphere |
| 14 | 9.346454099 | 7.952 | 1.487 / 70.44 | element 7, asphere |
| 15 | 53.36494381 | 0.777 | air | asphere |
| 16 | infinity | 1 | 1.517 / 64.2 |  |
| 17 | infinity | 1.009 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.4162347 | 3.567992E-06 | 0 | 0 | 0 |
| 2 | -0.1621617 | -1.060193E-05 | 0 | 0 | 0 |
| 3 | 0 | -2.509887E-05 | -6.119929E-07 | 3.698215E-08 | -3.062447E-10 |
| 4 | 0 | 1.399794E-04 | 2.322027E-07 | -1.343334E-07 | 3.505012E-09 |
| 5 | 0 | 4.797559E-05 | -1.803934E-06 | 0 | 0 |
| 6 | 0 | 6.503323E-05 | -6.074623E-07 | 0 | 0 |
| 8 | 0 | 1.833803E-04 | -5.433956E-06 | 0 | 0 |
| 9 | 0 | 1.535885E-04 | -1.023699E-06 | 0 | 0 |
| 10 | 0 | -2.831492E-04 | -2.020471E-06 | 0 | 0 |
| 11 | 0 | -1.526129E-04 | -6.606161E-07 | 0 | 0 |
| 12 | 0 | -2.322772E-04 | 2.4889E-06 | 0 | 0 |
| 13 | 0 | -2.562242E-04 | -1.478217E-06 | 0 | 0 |
| 14 | 0 | 1.575578E-05 | -8.660583E-06 | 2.049024E-07 | -4.410967E-09 |
| 15 | 0 | 3.368237E-04 | 5.143847E-06 | 4.329106E-08 | -8.440398E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5464 | mm | 0.0142 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -14.37 | mm | 0.115 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.106 | mm | 0.0888 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 20.211 | mm | 0.162 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 17.658 | mm | 0.141 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 13.658 | mm | 0.109 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.138 | mm | 0.0731 | printed | TABLE-US-00019 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 21.885 | mm | 0.175 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element3` (calculated 20.3825), `f_element6` (calculated -9.22014): printed
  element focal length is 1-2% off for the high-index, high-dispersion glass; apparently computed at
  another wavelength than the listed index.
