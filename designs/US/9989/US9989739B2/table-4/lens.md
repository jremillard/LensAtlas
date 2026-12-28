# Wide-angle lens, 7 elements, 3.491 mm, f/1.2

- lens: US9989739B2/table-4
- source: US9989739B2
- example: Table 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.491
- f_number: 1.2
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 6 aspheric surfaces. The focal length is 3.491 mm at f/1.2,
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
| 1 | 105.77466 | 9.58 | 1.497 / 81.61 | element 1 |
| 2 | 12.11435518 | 7.742 | air |  |
| 3 | -70.65413744 | 2.708 | 1.497 / 81.61 | element 2 |
| 4 | 7.434004523 | 7.852 | air |  |
| 5 | 56.07965209 | 16.902 | 1.565 / 58 | element 3, asphere |
| 6 | -9.332657402 | -1.348 | air | asphere |
| 7 | infinity | 1.398 | air | stop |
| 8 | 9.088711127 | 7.126 | 1.497 / 81.61 | element 4 |
| 9 | -20.68047362 | 0.087 | air |  |
| 10 | 29.19569482 | 1.078 | 1.65 / 21.4 | element 5, asphere |
| 11 | 4.877550495 | 1.209 | air | asphere |
| 12 | 8.93068353 | 3.657 | 1.497 / 81.61 | element 6 |
| 13 | -14.584666 | 0.798 | air |  |
| 14 | 27.97531686 | 2.315 | 1.65 / 21.4 | element 7, asphere |
| 15 | 22.45260241 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.188 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -30.25326 | -3.786096E-05 | 1.177966E-06 | -2.313949E-08 | 5.969896E-10 |
| 6 | -3.20995 | -1.886768E-04 | 2.376604E-06 | -3.547286E-08 | 3.904922E-10 |
| 10 | -39.92218 | -7.077328E-04 | 1.045076E-06 | 7.441971E-08 | -1.937058E-09 |
| 11 | -1.116992 | -7.151374E-04 | -1.74849E-07 | 4.489756E-07 | -1.624121E-08 |
| 14 | 33.02401 | -1.30045E-03 | -3.580369E-05 | 5.810344E-08 | -9.222662E-08 |
| 15 | -12.94042 | -8.060898E-04 | -5.180706E-05 | -3.1549E-07 | 3.187696E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4909 | mm | 0.014 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -28.433 | mm | 0.227 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.35 | mm | 0.107 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.572 | mm | 0.125 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.772 | mm | 0.11 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.094 | mm | 0.0728 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 11.726 | mm | 0.0938 | printed | TABLE-US-00004 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -208.052 | mm | 1.66 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -9.16912): element focal lengths are computed at the
  555 nm reference wavelength, the printed indices are d-line values (about 1% difference for
  high-dispersion material).
