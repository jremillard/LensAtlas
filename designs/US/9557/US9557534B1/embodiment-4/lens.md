# Wide-angle lens, 6 elements, 3.86 mm, f/2.44

- lens: US9557534B1/embodiment-4
- source: US9557534B1
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.86
- f_number: 2.44
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.86 mm at f/2.44, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.467 | 0.469 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.904 | 1.631 | air | asphere |
| 3 | -7.85 | 1.455 | 1.535 / 55.7 | element 2, asphere |
| 4 | -4.289 | 0.211 | air | asphere |
| 5 | infinity | -0.161 | air | stop |
| 6 | 3.337 | 1.658 | 1.535 / 55.7 | element 3, asphere |
| 7 | -2.025 | 0.05 | air | asphere |
| 8 | -49.206 | 0.46 | 1.639 / 23.5 | element 4, asphere |
| 9 | 2.33 | 0.468 | air | asphere |
| 10 | -21.809 | 0.881 | 1.544 / 55.9 | element 5, asphere |
| 11 | -2.95 | 1.436 | air | asphere |
| 12 | -3.588 | 0.45 | 1.544 / 55.9 | element 6, asphere |
| 13 | 7.718 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.391 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.76 | -5.9821E-03 | -7.8636E-04 | 9.1469E-05 | -1.9732E-06 | 0 | 0 | 0 |
| 2 | -0.75543 | 3.7421E-03 | -1.5065E-04 | -3.288E-04 | 2.01E-04 | -5.1136E-05 | 0 | 0 |
| 3 | -74.048 | -2.5007E-02 | 6.4738E-03 | -3.0693E-03 | 6.5986E-04 | -4.2494E-05 | 0 | 0 |
| 4 | -5.8072 | -1.3146E-02 | 4.1478E-04 | 1.0059E-03 | -2.9559E-04 | 9.1128E-05 | 0 | 0 |
| 6 | 1.0322 | -9.0744E-03 | -1.6976E-03 | -4.7807E-03 | 3.3713E-03 | -1.6924E-03 | 0 | 0 |
| 7 | -0.43223 | 5.1871E-02 | -5.2611E-02 | 2.8539E-02 | -9.8597E-03 | 1.32E-03 | 0 | 0 |
| 8 | -71.058 | -5.4942E-02 | 2.6904E-02 | -3.4342E-02 | 2.4995E-02 | -9.6867E-03 | 1.5913E-03 | 0 |
| 9 | -11.542 | 6.808E-03 | 5.5222E-03 | -7.1324E-03 | 4.4178E-03 | -1.3392E-03 | 1.6767E-04 | 0 |
| 10 | 54.872 | -4.9272E-03 | 7.8068E-03 | -2.7051E-03 | 7.5006E-04 | -4.302E-05 | -1.9097E-05 | 0 |
| 11 | 0.099916 | 9.7236E-03 | -2.1689E-03 | 3.3493E-03 | -1.589E-03 | 4.8604E-04 | -5.476E-05 | 0 |
| 12 | -0.021374 | -7.0814E-03 | 2.6686E-04 | 9.8391E-04 | -3.3637E-04 | 5.7637E-05 | -4.6995E-06 | 1.4539E-07 |
| 13 | -57.462 | -5.9767E-03 | -2.0385E-03 | 8.9426E-04 | -1.9474E-04 | 2.2627E-05 | -1.3887E-06 | 3.6075E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.86 | mm | 0.0154 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.68 | mm | 0.0694 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 15.47 | mm | 0.124 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.64 | mm | 0.0211 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.47 | mm | 0.0278 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.17 | mm | 0.0494 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.44 | mm | 0.0355 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
