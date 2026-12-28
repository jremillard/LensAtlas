# Wide-angle lens, 7 elements, 3.437 mm, f/1.2

- lens: US9989738B2/embodiment-2
- source: US9989738B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.437
- f_number: 1.2
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 8 aspheric surfaces. The focal length is 3.437 mm at f/1.2,
with a half field of 100 degrees.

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
| 1 | 86.50757318 | 9.279 | 1.639 / 44.87 | element 1 |
| 2 | 12.05392749 | 8.473 | air |  |
| 3 | -37.44949696 | 2.801 | 1.497 / 81.61 | element 2 |
| 4 | 8.93672877 | 6.19 | air |  |
| 5 | 51.88883742 | 24.538 | 1.565 / 54.5 | element 3, asphere |
| 6 | -12.72923643 | -1.247 | air | asphere |
| 7 | infinity | 2.521 | air | stop |
| 8 | 10.10585928 | 6.786 | 1.497 / 81.61 | element 4 |
| 9 | -34.53027878 | 2.035 | air |  |
| 10 | -26.46080081 | 1.608 | 1.65 / 21.4 | element 5, asphere |
| 11 | 5.567221984 | 0.237 | air | asphere |
| 12 | 7.145920088 | 4.996 | 1.565 / 58 | element 6, asphere |
| 13 | -16.64147034 | 0.48 | air | asphere |
| 14 | 8.716076519 | 3.65 | 1.565 / 58 | element 7, asphere |
| 15 | 17.72512039 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.738 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 11.46735 | -3.949023E-06 | 8.219508E-07 | -6.550587E-09 | 1.404898E-10 |
| 6 | -2.785265 | -5.401769E-05 | 4.584962E-07 | -7.306179E-09 | 9.450697E-11 |
| 10 | 5.261186 | -1.89595E-04 | 4.999297E-07 | 5.663454E-08 | -8.225956E-10 |
| 11 | -2.471963 | 1.224866E-05 | 3.303553E-06 | -6.429313E-08 | -3.863433E-10 |
| 12 | -3.876077 | 3.705964E-04 | 5.472397E-06 | 3.53316E-08 | -2.607466E-10 |
| 13 | -12.83379 | 2.125013E-04 | 1.47201E-05 | 7.95568E-09 | 1.689258E-08 |
| 14 | 0.2542249 | 1.418949E-05 | 1.322261E-06 | -1.831555E-07 | 7.925925E-09 |
| 15 | -14.73798 | -4.619094E-04 | -6.666258E-06 | -1.307515E-07 | 2.829544E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4371 | mm | 0.0137 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -22.937 | mm | 0.183 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.2 | mm | 0.114 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 20.903 | mm | 0.167 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 16.53 | mm | 0.132 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.881 | mm | 0.055 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.546 | mm | 0.0764 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 26.389 | mm | 0.211 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -6.93893): element focal lengths are computed at the
  555 nm reference wavelength, the printed indices are d-line values (about 1% difference for
  high-dispersion material).
