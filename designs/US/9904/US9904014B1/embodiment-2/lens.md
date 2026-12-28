# Wide-angle lens, 7 elements, 2.994 mm, f/1.6

- lens: US9904014B1/embodiment-2
- source: US9904014B1
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.994
- f_number: 1.6
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 2.994 mm at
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
| 1 | 41.92839302 | 5.803 | 1.702 / 41.15 | element 1, asphere |
| 2 | 11.47631436 | 7.841 | air | asphere |
| 3 | 18.81433042 | 0.911 | 1.882 / 37.22 | element 2, asphere |
| 4 | 7.630116852 | 8.965 | air | asphere |
| 5 | -21.08840147 | 16.749 | 1.923 / 20.88 | element 3, asphere |
| 6 | -17.7158751 | 10.061 | air | asphere |
| 7 | infinity | 0.2 | air | stop |
| 8 | 9.66596437 | 3.564 | 1.583 / 59.46 | element 4, asphere |
| 9 | -11.21858218 | 0.2 | air | asphere |
| 10 | -44.0820068 | 0.863 | 1.923 / 20.88 | element 5, asphere |
| 11 | 10.49260784 | 1.201 | air | asphere |
| 12 | 9.186649337 | 6.184 | 1.553 / 71.68 | element 6, asphere |
| 13 | -18.41648295 | 0.117 | air | asphere |
| 14 | 14.07670086 | 0.5 | 1.643 / 22.47 | element 7, asphere |
| 15 | 11.24405549 | 4.84 | air | asphere |
| 16 | infinity | 1 | 1.517 / 64.2 |  |
| 17 | infinity | 1.013 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.3527462 | -6.593757E-08 | -1.293185E-09 | -1.581778E-13 | 5.317944E-16 |
| 2 | -0.2426472 | -8.18669E-05 | 2.119346E-07 | 9.520071E-21 | 5.727197E-25 |
| 3 | 0 | 1.232319E-05 | -5.790714E-08 | -3.350727E-10 | -9.32801E-14 |
| 4 | 0 | 1.701808E-04 | -1.775052E-06 | -1.413708E-17 | 5.362004E-22 |
| 5 | 0 | -6.398095E-05 | -1.378056E-08 | -7.174936E-10 | 2.119181E-11 |
| 6 | -0.43883 | 3.283548E-06 | 6.446245E-08 | -3.879021E-11 | -2.394856E-12 |
| 8 | -1 | -3.411462E-05 | -1.301464E-06 | 4.56241E-08 | -2.025042E-09 |
| 9 | -0.8096204 | 6.391967E-04 | -9.887468E-06 | 5.119961E-08 | -4.804411E-10 |
| 10 | -0.7056286 | 1.457768E-04 | 3.878285E-06 | -1.924083E-07 | 2.094605E-09 |
| 11 | -0.8048996 | -1.247646E-04 | 1.082581E-06 | 7.213805E-08 | -3.340129E-09 |
| 12 | 0 | -8.467622E-05 | -5.724168E-07 | 8.990285E-08 | -6.6713E-10 |
| 13 | 0 | 4.064439E-05 | 4.123727E-08 | -1.980924E-07 | 3.987454E-09 |
| 14 | 0.7996445 | 2.135766E-04 | -1.30963E-04 | 2.516758E-06 | -7.85001E-09 |
| 15 | 0.2805483 | 5.29117E-04 | -1.500879E-04 | 4.054295E-06 | -2.706527E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9939 | mm | 0.012 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -24.342 | mm | 0.195 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.058 | mm | 0.12 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 35.065 | mm | 0.281 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.474 | mm | 0.0758 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.037 | mm | 0.0723 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 12.009 | mm | 0.0961 | printed | TABLE-US-00004 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -92.711 | mm | 0.742 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element3` (calculated 35.4694), `f_element5` (calculated -9.11315):
  patent's element focal length is at the 555 nm reference; the printed index 1.923 is the d-line
  value.
