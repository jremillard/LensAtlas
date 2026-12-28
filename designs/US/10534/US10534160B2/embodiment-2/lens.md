# Miniature camera lens, 6 elements, 4.211 mm, f/2.2

- lens: US10534160B2/embodiment-2
- source: US10534160B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.211
- f_number: 2.2
- half_field_deg: 42.59
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.211 mm at f/2.2, with a half field of
42.59 degrees.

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
- Half field: 42.59 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.885 | 0.668 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 5.968 | 0.057 | air | 2 in the patent, asphere |
| 4 | 6.101 | 0.25 | 1.902 / 25.1 | 3 in the patent, element 2, asphere |
| 5 | 3.586 | 0.305 | air | 4 in the patent, asphere |
| 6 | -38.18 | 0.502 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -3.827 | 0.329 | air | 6 in the patent, asphere |
| 8 | -4.906 | 0.162 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | -7.597 | 0.333 | air | 8 in the patent, asphere |
| 10 | 3.032 | 0.424 | 1.713 / 53.87 | 9 in the patent, element 5, asphere |
| 11 | -350.442 | 0.781 | air | 10 in the patent, asphere |
| 12 | -1.267 | 0.2 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | -12.221 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.439 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.17444 | 1.4174E-02 | -1.0411E-02 | -4.738E-03 | 1.5169E-02 | -4.2722E-03 | 4.6304E-03 | -7.3184E-03 |
| 3 | 16.951 | -1.4594E-01 | 1.1394E-01 | -2.5379E-02 | -2.6542E-02 | 1.5367E-02 | 8.9443E-03 | -8.7633E-03 |
| 4 | 20.372 | -1.5837E-01 | 1.5964E-01 | -6.2585E-02 | -2.3472E-02 | 1.0419E-02 | 1.1706E-02 | -4.5965E-03 |
| 5 | 5.0514 | -5.5237E-02 | 8.6136E-02 | -2.8666E-02 | 8.6383E-03 | -4.1696E-02 | 4.035E-02 | -1.042E-02 |
| 6 | 0 | -6.1082E-02 | 2.6061E-03 | 2.4468E-03 | -9.2874E-03 | 2.4426E-02 | -2.9362E-02 | 1.4995E-02 |
| 7 | 2.5737 | -7.5754E-02 | -1.5093E-02 | 4.0528E-03 | 2.0131E-03 | -1.405E-02 | 9.2651E-03 | -1.8863E-03 |
| 8 | -54.61 | -1.24E-01 | 7.0175E-02 | -1.4207E-02 | -1.2497E-04 | 2.5278E-03 | -1.2734E-03 | 1.4936E-04 |
| 9 | -4.2555 | -1.2244E-01 | 6.0875E-02 | -8.2549E-04 | -2.1349E-03 | -3.4032E-04 | 1.1489E-04 | 2.9988E-06 |
| 10 | -0.81142 | -5.8792E-02 | -6.1847E-04 | -5.5988E-04 | -9.5823E-04 | 5.8211E-04 | -1.8804E-04 | 2.5167E-05 |
| 11 | -38370 | 2.9057E-02 | -3.191E-02 | 8.9993E-03 | -1.5479E-03 | 1.7892E-04 | -1.579E-05 | 8.6621E-07 |
| 12 | -1.6707 | 2.1779E-02 | -1.5665E-02 | 5.8275E-03 | -9.8789E-04 | 9.0118E-05 | -4.1724E-06 | 9.0572E-08 |
| 13 | -328.6 | 6.272E-03 | -8.3246E-03 | 2.6419E-03 | -5.1221E-04 | 5.2698E-05 | -2.6629E-06 | 5.7878E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.211 | mm | 0.0168 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.59 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
