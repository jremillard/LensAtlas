# Wide-angle lens, 7 elements, 3.382 mm, f/1.4

- lens: US9989739B2/table-19
- source: US9989739B2
- example: Table 19, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.382
- f_number: 1.4
- half_field_deg: 87.63
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 6 aspheric surfaces. The focal length is 3.382 mm at f/1.4,
with a half field of 87.63 degrees.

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
- Half field: 87.6259 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.15383091 | 5.626 | 1.497 / 81.61 | element 1 |
| 2 | 10.77981258 | 6.162 | air |  |
| 3 | 2669.769895 | 1.949 | 1.497 / 81.61 | element 2 |
| 4 | 6.899143101 | 3.645 | air |  |
| 5 | 57.28991271 | 18.343 | 1.702 / 41.15 | element 3 |
| 6 | -12.75697786 | 0.393 | air |  |
| 7 | infinity | -0.343 | air | stop |
| 8 | 5.537403746 | 3.795 | 1.497 / 81.61 | element 4 |
| 9 | -41.19487234 | 0.366 | air |  |
| 10 | 58.63524425 | 0.922 | 1.65 / 21.4 | element 5, asphere |
| 11 | 5.135704603 | 0.746 | air | asphere |
| 12 | 8.874664778 | 3.236 | 1.565 / 58 | element 6, asphere |
| 13 | -16.41217371 | 1.206 | air | asphere |
| 14 | 21.17676571 | 2.515 | 1.65 / 21.4 | element 7, asphere |
| 15 | 15.17054754 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -50 | -4.60927E-03 | 3.495656E-04 | -1.325821E-05 | 2.013177E-07 |
| 11 | 0.6430502 | -6.101545E-03 | 3.422638E-04 | -1.680643E-05 | 3.986143E-07 |
| 12 | 3.044493 | -1.376454E-03 | -1.392524E-04 | 5.416759E-06 | -4.7991E-07 |
| 13 | 13.53321 | -1.428821E-03 | 1.737613E-05 | -4.580032E-06 | 1.035101E-07 |
| 14 | 25.52806 | -4.602102E-03 | -2.777728E-05 | -6.573937E-06 | 3.873176E-08 |
| 15 | -0.8540344 | -1.465394E-03 | -6.377784E-05 | -5.984865E-08 | 3.537756E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3821 | mm | 0.0135 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -24.96 | mm | 0.2 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.89 | mm | 0.111 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.605 | mm | 0.133 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.071 | mm | 0.0806 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.647 | mm | 0.0692 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.656 | mm | 0.0852 | printed | TABLE-US-00019 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -97.827 | mm | 0.783 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -8.71874): element focal lengths are computed at the
  555 nm reference wavelength, the printed indices are d-line values (about 1% difference for
  high-dispersion material).
