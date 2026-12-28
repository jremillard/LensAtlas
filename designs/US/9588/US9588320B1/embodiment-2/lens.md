# Wide-angle lens, 6 elements, 3.145 mm, f/1.4

- lens: US9588320B1/embodiment-2
- source: US9588320B1
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.145
- f_number: 1.4
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 8 aspheric surfaces. The focal length is 3.145 mm at f/1.4,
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
- Half field: 100.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.84844558 | 2.833 | 1.723 / 37.99 | element 1 |
| 2 | 8.766898202 | 6.56 | air |  |
| 3 | -25.95359571 | 2.259 | 1.565 / 58 | element 2, asphere |
| 4 | 7.848619572 | 4.037 | air | asphere |
| 5 | 61.93181546 | 3.281 | 1.904 / 31.32 | element 3 |
| 6 | -17.09179452 | 11.383 | air |  |
| 7 | infinity | -0.259 | air | stop |
| 8 | 6.990367353 | 2.236 | 1.565 / 58 | element 4, asphere |
| 9 | -10.58231944 | 0.533 | air | asphere |
| 10 | -163.3075758 | 0.917 | 1.65 / 21.4 | element 5, asphere |
| 11 | 4.853016038 | 0.852 | air | asphere |
| 12 | 4.681969379 | 4.914 | 1.565 / 58 | element 6, asphere |
| 13 | 895.826502 | 1 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.13 |  |
| 15 | infinity | 2.668 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.05353503 | -5.497483E-05 | -4.195174E-07 | -1.3633E-09 | 2.593E-11 |
| 4 | -0.1239962 | -5.198869E-06 | -3.396746E-06 | -2.844401E-08 | -1.6314E-10 |
| 8 | -1.19064 | 3.807807E-04 | 1.980718E-05 | -1.059528E-06 | 2.189356E-08 |
| 9 | -22.26796 | -3.995256E-04 | 1.438412E-05 | -3.794477E-07 | 1.017924E-08 |
| 10 | -50.00103 | -9.664339E-04 | 1.820277E-06 | 2.757532E-06 | -6.801903E-08 |
| 11 | -3.989494 | 5.610474E-05 | 2.109201E-05 | 1.917188E-06 | -2.98304E-09 |
| 12 | -0.702459 | -1.037912E-03 | 2.422515E-05 | -1.36966E-07 | -3.54267E-09 |
| 13 | 50 | 1.062369E-03 | 1.166398E-05 | -3.215606E-07 | -1.989203E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.145 | mm | 0.0126 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -14.737 | mm | 0.118 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.381 | mm | 0.083 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.035 | mm | 0.12 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.786 | mm | 0.0623 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.175 | mm | 0.0574 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.288 | mm | 0.0663 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 4 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element5` (calculated -7.23517): element focal length computed at the 555 nm
  reference wavelength while the listed index/Abbe are d-line values; high-dispersion element
  differs by 1-2%.
