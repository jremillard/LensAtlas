# Miniature camera lens, 5 elements, 3.61 mm, f/2.21

- lens: US10830998B2/embodiment-1
- source: US10830998B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.61
- f_number: 2.21
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD from the patent "Imaging
lens and imaging device having the same". It has 5 elements and 9 aspheric surfaces. The focal
length is 3.61 mm at f/2.21, with a half field of 39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.895 | 0.64 | 1.5439 / 56 | element 1, asphere |
| 3 | -49.462 | 0.108 | air | asphere |
| 4 | 21.725 | 0.258 | 1.6613 / 20.4 | element 2, asphere |
| 5 | 3.885 | 0.763 | air | asphere |
| 6 | -26.121 | 1 | 1.5439 / 56 | element 3, asphere |
| 7 | -1.573 | 0.239 | air | asphere |
| 8 | 3.156 | 0.308 | 1.5346 / 56.2 | element 4, asphere |
| 9 | 1.569 | 0.588 | air | asphere |
| 10 | infinity | 0.217 | 1.615 / 26 | element 5 |
| 11 | 2.467 | 0.522 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.2734 | -0.002703 | 0.016518 | -0.0087438 | -0.0039883 | -0.0029941 | -0.0070128 | -0.0041906 |
| 3 | 0 | -0.0082564 | -0.033832 | -0.021369 | -0.0072873 | -1.0788E-04 | -0.0019141 | -4.7117E-04 |
| 4 | 0 | 0.0072144 | -0.028714 | 0.010798 | -0.0011613 | 0.0049723 | 0.0067363 | 0.0060194 |
| 5 | 1.1041 | 0.0057379 | 0.028334 | 0.030583 | -0.010648 | 0.0027861 | 0.0011835 | 0.0090581 |
| 6 | 0 | 0.0060524 | 0.0042009 | -0.020887 | 0.001777 | 0.0015126 | 0.0054207 | -4.3961E-04 |
| 7 | -1.8213 | 0.0442 | -0.038279 | 4.1828E-05 | 0.002454 | 0.001151 | 3.47E-04 | 1.7627E-04 |
| 8 | 0 | 0.083929 | -0.19791 | 0.012322 | 0.012867 | 0.0025073 | 9.271E-05 | 2.2347E-04 |
| 9 | -3.4831 | 0.047384 | -0.056678 | -0.013698 | 0.0087945 | 0.0021043 | -6.1634E-05 | -1.8642E-04 |
| 11 | -3.8636 | -0.015863 | -0.02893 | 2.9892E-04 | 0.001307 | 3.4219E-04 | 4.9726E-05 | 1.7718E-05 |

| surface | A10 | A11 | A12 | A13 |
|---|---|---|---|---|
| 2 | -0.0068328 | -0.0026115 | -0.0019848 | -5.6164E-04 |
| 3 | -0.002945 | -0.0017939 | 0.0026397 | 0.0025757 |
| 4 | 0.0045625 | 0.0032336 | 0.001952 | 5.6553E-04 |
| 5 | 0.0035266 | 0.001854 | 0.0021151 | 4.0744E-04 |
| 6 | -5.32E-04 | 0.0012309 | -6.49E-04 | -8.3074E-04 |
| 7 | -4.4308E-04 | -1.2629E-04 | -7.0594E-05 | -5.1128E-05 |
| 8 | -8.2329E-04 | -2.6595E-04 | 1.0144E-04 | 9.5612E-05 |
| 9 | -7.0919E-05 | -1.9488E-05 | -2.5398E-06 | -7.2025E-07 |
| 11 | 4.9784E-06 | -4.5673E-07 | -1.8997E-07 | -1.1589E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.61 | mm | 0.0144 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.01 | mm | 0.0321 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.0 deg | 2.946 | mm | 0.0589 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 2.34088): the printed height is that without distortion.
