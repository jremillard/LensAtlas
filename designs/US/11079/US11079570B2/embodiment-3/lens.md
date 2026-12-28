# Infrared lens, 6 elements, 5.94 mm, f/1.34

- lens: US11079570B2/embodiment-3
- source: US11079570B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: infrared lens
- elements: 6
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 5.94
- f_number: 1.34
- half_field_deg: 27
- wavelength_um: 1.55
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly
and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is 5.94 mm at
f/1.34, with a half field of 27 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 1.55 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.8 | air | stop |
| 2 | 2.702 | 1.947 | 1.531 / 56 | element 1, asphere |
| 3 | 6.594 | 0.275 | air | asphere |
| 4 | 2.728 | 0.592 | 1.62 / 20.4 | element 2, asphere |
| 5 | 2.548 | 0.514 | air | asphere |
| 6 | infinity | 0.187 | air |  |
| 7 | 8.247 | 0.464 | 1.531 / 56 | element 3, asphere |
| 8 | 10.036 | 0.443 | air | asphere |
| 9 | 8.954 | 0.411 | 1.531 / 56 | element 4, asphere |
| 10 | -6.907 | 0.058 | air | asphere |
| 11 | 21.441 | 0.403 | 1.498 / 56.8 | element 5, asphere |
| 12 | 2.396 | 0.273 | air | asphere |
| 13 | 2.516 | 0.4 | 1.531 / 56 | element 6, asphere |
| 14 | 2.235 | 0.5 | air | asphere |
| 15 | infinity | 0.21 | 1.501 / 64.2 |  |
| 16 | infinity | 0.304 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.4243 | 2.4938E-02 | -3.9585E-03 | 5.5701E-04 | -1.0552E-05 | -2.2308E-05 | 4.0809E-06 | -3.2654E-07 |
| 3 | 4.6984 | -2.5223E-02 | 2.9089E-03 | -1.4257E-03 | 3.277E-04 | -3.0176E-05 | -2.8309E-07 | 1.1134E-07 |
| 4 | -1.7305 | -1.619E-02 | -2.1271E-03 | 1.8608E-03 | -1.9667E-03 | 1.0048E-03 | -2.0032E-04 | 1.5417E-05 |
| 5 | -9.223 | 6.5036E-02 | -5.6776E-02 | 5.9417E-02 | -5.1071E-02 | 2.7713E-02 | -8.1227E-03 | 1.0019E-03 |
| 7 | 4.7889 | -2.6556E-02 | -1.3605E-02 | 2.4785E-02 | -2.8162E-02 | 1.6707E-02 | -5.3938E-03 | 6.9775E-04 |
| 8 | -42.497 | -3.3342E-02 | -1.562E-02 | 2.8974E-02 | -2.9225E-02 | 1.5147E-02 | -4.1001E-03 | 4.5388E-04 |
| 9 | -20.552 | -4.4687E-02 | 5.7202E-02 | -4.4798E-02 | 1.5418E-02 | -3.6875E-03 | 4.8399E-04 | -1.3086E-05 |
| 10 | -15.53 | 6.4169E-03 | 6.0953E-02 | -4.8753E-02 | 1.5632E-02 | -2.6207E-03 | 2.3414E-04 | -9.0264E-06 |
| 11 | -7.3319 | 1.3421E-02 | -3.0623E-02 | 1.3134E-02 | -2.6451E-03 | 2.8134E-04 | -1.4995E-05 | 3.0803E-07 |
| 12 | -0.47687 | -5.3808E-02 | 5.5983E-04 | 3.311E-03 | -1.3074E-03 | 2.312E-04 | -2.0897E-05 | 7.8668E-07 |
| 13 | -17.435 | -5.3745E-02 | 2.1805E-02 | -4.3855E-03 | 3.7292E-04 | -5.503E-06 | -4.9583E-07 | 0 |
| 14 | -10.892 | -6.701E-02 | 2.3543E-02 | -7.3939E-03 | 1.631E-03 | -2.1269E-04 | 1.4948E-05 | -4.3748E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.94 | mm | 0.0238 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.35 | mm | 0.0588 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 238.51 | mm | 1.91 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 80.01 | mm | 0.64 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.41 | mm | 0.0593 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.45 | mm | 0.0436 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -74.41 | mm | 0.595 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element2` (calculated 240.75): printed 238.51, table gives 240.75; weak
  element, sensitive to rounding.
