# Wide-angle lens, 6 elements, 2.856 mm, f/1.6

- lens: US10558015B2/embodiment-5
- source: US10558015B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.856
- f_number: 1.6
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 4 aspheric surfaces. The focal length is 2.856 mm at f/1.6,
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
| 1 | 101.6590332 | 6.845 | 1.497 / 81.61 | element 1 |
| 2 | 9.323378283 | 6.375 | air |  |
| 3 | -35.12974147 | 2.095 | 1.497 / 81.61 | element 2 |
| 4 | 7.79031713 | 14.654 | air |  |
| 5 | 14.56844242 | 5.834 | 1.565 / 58 | element 3, asphere |
| 6 | -7.314881266 | -1.05 | air | asphere |
| 7 | infinity | 2.016 | air | stop |
| 8 | 6.735765976 | 2.898 | 1.517 / 64.2 | element 4 |
| 9 | -11.96388133 | 0.059 | air |  |
| 10 | -18.49414222 | 3.004 | 2.003 / 19.32 | element 5 |
| 11 | 7.267793195 | 1.764 | air |  |
| 12 | 10.27041163 | 3.105 | 1.565 / 58 | element 6, asphere |
| 13 | -58.29395728 | 0.8 | air | asphere |
| 14 | infinity | 0.5 | 1.517 / 64.13 |  |
| 15 | infinity | -0.002 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -21.35118 | 1.601261E-04 | -5.602887E-05 | 1.532181E-06 | -6.230794E-08 |
| 6 | 0.6375422 | 2.842179E-04 | 3.788177E-06 | -3.993838E-07 | 2.233592E-08 |
| 12 | 6.983461 | -3.331122E-03 | -2.359219E-04 | 1.047502E-05 | -3.208896E-06 |
| 13 | 48.10603 | -5.550626E-04 | -1.001153E-04 | -2.060758E-05 | 1.038766E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.856 | mm | 0.0114 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -21.128 | mm | 0.169 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.596 | mm | 0.101 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.509 | mm | 0.0761 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.78 | mm | 0.0702 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.87 | mm | 0.039 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 15.663 | mm | 0.125 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -4.91486): printed element focal length differs about
  1% from the listed index (high-dispersion material), apparently another wavelength.
