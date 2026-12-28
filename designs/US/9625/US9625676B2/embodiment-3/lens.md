# Wide-angle lens, 5 elements, 3.04 mm, f/1.6

- lens: US9625676B2/embodiment-3
- source: US9625676B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.04
- f_number: 1.6
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.04 mm at f/1.6,
with a half field of 50 degrees.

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
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.01439 | 0.750426 | 1.514 / 56.8 | element 1, asphere |
| 2 | 2.0407 | 3.602079 | air | asphere |
| 3 | infinity | -0.41192 | air | stop |
| 4 | 2.45222 | 0.895428 | 1.565 / 58 | element 2, asphere |
| 5 | 6.7059 | 0.560941 | air | asphere |
| 6 | 16.39663 | 0.932245 | 1.565 / 58 | element 3, asphere |
| 7 | -6.07374 | 0.656244 | air | asphere |
| 8 | 4.42136 | 1.816338 | 1.565 / 58 | element 4, asphere |
| 9 | -2.38293 | 0.404703 | air | asphere |
| 10 | -1.64664 | 0.644876 | 1.65 / 21.4 | element 5, asphere |
| 11 | 23.53223 | 0.1 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.340754 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.188212 | 7.68638E-04 | 4.63031E-04 | 3.17897E-05 | -1.7736E-05 | 1.62062E-06 | -4.91604E-08 |
| 2 | -1.927558 | 3.07042E-02 | -3.56515E-03 | 2.06226E-03 | -1.57112E-04 | -4.694E-05 | 7.39998E-06 |
| 4 | -6.483417 | 5.43977E-02 | -7.98057E-03 | -3.53704E-04 | 2.84484E-03 | -1.02505E-03 | 1.91368E-04 |
| 5 | 17.661231 | 7.24169E-03 | -8.35956E-03 | 1.30343E-02 | -6.95135E-03 | 1.36626E-03 | 3.5883E-04 |
| 6 | -50 | -2.98521E-02 | -7.17571E-03 | 4.28411E-03 | -5.49235E-03 | 1.23207E-03 | -4.10727E-04 |
| 7 | -35.446479 | -6.31537E-02 | 6.03804E-03 | 4.67416E-03 | -8.03112E-03 | 3.31979E-03 | -5.3568E-04 |
| 8 | -31.675225 | -1.90351E-03 | -1.80684E-03 | -1.67035E-03 | 4.79102E-04 | -5.59413E-05 | 3.7044E-07 |
| 9 | -2.470764 | -2.34691E-04 | 2.48121E-03 | -5.86228E-04 | -1.95503E-04 | 1.88094E-05 | 1.13259E-06 |
| 10 | -1.570351 | -4.25006E-04 | -1.59178E-04 | -3.75218E-05 | -9.21011E-05 | -1.1018E-05 | 3.53632E-06 |
| 11 | 49.288992 | -4.6257E-03 | -7.10887E-04 | 3.42924E-05 | 2.8873E-06 | 3.68463E-07 | -4.74132E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.03968 | mm | 0.0122 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.24529 | mm | 0.074 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.33819 | mm | 0.0507 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.93877 | mm | 0.0635 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.02394 | mm | 0.0242 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.32439 | mm | 0.0186 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.0 deg | 3.74 | mm | 0.0748 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element5` (calculated -2.34397): element focal length computed at the 555 nm
  reference wavelength while the 1.65/21.4 index is a d-line value (about 0.8-0.9%).
