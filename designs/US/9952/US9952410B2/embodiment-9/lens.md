# Wide-angle lens, 6 elements, 1.26 mm, f/2.05

- lens: US9952410B2/embodiment-9
- source: US9952410B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.26
- f_number: 2.05
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.26 mm at f/2.05, with a half field of 80 degrees.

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
- Half field: 80.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.949 | 0.997 | 1.515 / 56.5 | element 1, asphere |
| 2 | 1.33 | 1.831 | air | asphere |
| 3 | -2.599 | 0.817 | 1.65 / 21.5 | element 2, asphere |
| 4 | -2.614 | 0.908 | air | asphere |
| 5 | 2.541 | 0.633 | 1.544 / 55.9 | element 3, asphere |
| 6 | -1.914 | -0.167 | air | asphere |
| 7 | infinity | 0.608 | air | stop |
| 8 | -3.149 | 0.654 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.94 | 0.057 | air | asphere |
| 10 | -1.611 | 0.452 | 1.66 / 20.4 | element 5, asphere |
| 11 | 2.493 | 0.136 | air | asphere |
| 12 | -8.583 | 0.784 | 1.544 / 55.9 | element 6, asphere |
| 13 | -1.73 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.594 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -90 | 3.216E-03 | -3.8705E-04 | 2.5306E-05 | -6.2921E-07 | 0 | 0 |
| 2 | -0.51301 | -4.4469E-02 | 1.7093E-02 | -8.3735E-03 | 1.1275E-03 | 0 | 0 |
| 3 | 0.77116 | -4.5947E-02 | 2.6968E-02 | 8.8333E-03 | -6.8889E-03 | 8.9159E-04 | 0 |
| 4 | 2.4334 | 2.8746E-02 | 1.8152E-02 | 1.3135E-02 | -5.8476E-03 | 1.5844E-03 | 0 |
| 5 | -20.085 | 1.3128E-01 | -2.7472E-02 | -3.3557E-01 | 5.8671E-01 | -3.8331E-01 | 0 |
| 6 | -11.771 | -1.3541E-01 | 1.6292E-01 | -2.2729E-01 | 1.3818E-01 | -6.5929E-02 | 0 |
| 8 | -33.055 | -1.0245E-02 | 2.9766E-01 | -1.0634E+00 | 1.3928E+00 | -6.8491E-01 | 0 |
| 9 | -1.3269 | 8.4733E-01 | -1.7688E+00 | 1.6301E+00 | -6.9056E-01 | 5.3425E-02 | 0 |
| 10 | -0.027715 | 4.4928E-01 | -1.2952E+00 | 1.2645E+00 | -5.2058E-01 | -5.8094E-03 | 0 |
| 11 | -41.446 | 1.3835E-01 | -3.0256E-01 | 2.9131E-01 | -1.4631E-01 | 2.7529E-02 | 0 |
| 12 | 33.974 | 3.3432E-01 | -2.965E-01 | 1.1357E-01 | 1.6754E-02 | -2.7245E-02 | 6.1869E-03 |
| 13 | -0.51633 | 2.0671E-01 | -7.3542E-02 | 5.3116E-02 | -5.2807E-02 | 2.71E-02 | -4.8275E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.26 | mm | 0.006 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.35 | mm | 0.0188 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 34.07 | mm | 0.273 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.11 | mm | 0.0169 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.23 | mm | 0.0178 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.42 | mm | 0.0114 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.83 | mm | 0.0306 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
