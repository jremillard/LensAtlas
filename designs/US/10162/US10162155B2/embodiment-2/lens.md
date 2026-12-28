# Wide-angle lens, 5 elements, 3.009 mm, f/1.7

- lens: US10162155B2/embodiment-2
- source: US10162155B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.009
- f_number: 1.7
- half_field_deg: 52.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.009 mm at
f/1.7, with a half field of 52.5 degrees.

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
- Half field: 52.5007 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.54304371 | 0.68 | 1.636 / 23.89 | element 1, asphere |
| 2 | 100 | 0.551 | air | asphere |
| 3 | infinity | 0.113 | air | stop |
| 4 | 16.40354334 | 0.822 | 1.545 / 55.96 | element 2, asphere |
| 5 | -4.200216669 | 0.1 | air | asphere |
| 6 | -6.922558738 | 0.35 | 1.642 / 22.46 | element 3, asphere |
| 7 | -10.48681732 | 0.302 | air | asphere |
| 8 | -2.480446156 | 1.054 | 1.545 / 55.96 | element 4, asphere |
| 9 | -1.109227933 | 0.1 | air | asphere |
| 10 | 1.446365148 | 0.596 | 1.584 / 29.88 | element 5, asphere |
| 11 | 0.81066132 | 0.732 | air | asphere |
| 12 | infinity | 0.345 | 1.517 / 64.13 |  |
| 13 | infinity | 0.555 | air |  |
| 14 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 13.95787 | 3.061326E-02 | -1.234358E-02 | 1.02519E-02 | -5.279097E-03 | 1.598266E-03 | -2.43105E-04 | 1.428294E-05 |
| 2 | -0.0001994581 | 5.036655E-02 | 5.942276E-03 | -3.23536E-02 | 3.115199E-02 | -1.313256E-02 | 2.504598E-03 | -1.701975E-04 |
| 4 | -90 | -6.915344E-02 | 3.957577E-01 | -2.092311E+00 | 6.385245E+00 | -1.143309E+01 | 1.082129E+01 | -4.241636E+00 |
| 5 | -0.7032157 | -1.203733E-01 | -1.309278E-01 | -3.987683E-01 | 1.866729E+00 | -2.706876E+00 | 1.730225E+00 | -4.252315E-01 |
| 6 | -45.61629 | 1.513314E-02 | -8.025813E-01 | 8.021481E-01 | 4.376162E-01 | -1.40779E+00 | 9.562987E-01 | -2.103187E-01 |
| 7 | -90 | 2.019409E-01 | -6.730876E-01 | 8.938027E-01 | -6.882684E-01 | 3.105279E-01 | -7.961701E-02 | 9.412693E-03 |
| 8 | -47.03634 | -1.300848E-02 | 1.135468E-01 | -2.515987E-01 | 2.426419E-01 | -1.217067E-01 | 3.036839E-02 | -2.94346E-03 |
| 9 | -1.458589 | 7.26341E-02 | -1.302911E-01 | 1.443657E-01 | -1.139805E-01 | 5.697498E-02 | -1.647055E-02 | 2.666532E-03 |
| 10 | -6.70809 | 1.426567E-02 | -7.350377E-02 | 4.885156E-02 | -2.0113E-02 | 5.716857E-03 | -1.103635E-03 | 1.346633E-04 |
| 11 | -3.295354 | -2.268671E-02 | -1.901703E-02 | 1.570661E-02 | -5.990225E-03 | 1.362229E-03 | -1.933345E-04 | 1.67271E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 3.563326E-05 | -1.358171E-05 |
| 9 | -2.254766E-04 | 7.798246E-06 |
| 10 | -9.181748E-06 | 2.637471E-07 |
| 11 | -8.055999E-07 | 1.6532E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.0091 | mm | 0.012 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 26.497 | mm | 0.212 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.209 | mm | 0.0497 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -32.712 | mm | 0.262 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.889 | mm | 0.0231 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.808 | mm | 0.0385 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 52.5007 deg | 4 | mm | 0.08 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, refractive indices, Abbe numbers, conic constants.
- **Doubtful value** `f_element3` (calculated -32.992): printed focal length is at the 555 nm
  reference wavelength; the table index 1.642 is a d-line value.
