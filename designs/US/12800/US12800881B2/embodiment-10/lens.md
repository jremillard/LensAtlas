# Infrared lens, 6 elements, 3.22 mm, f/1.75

- lens: US12800881B2/embodiment-10
- source: US12800881B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: infrared lens
- elements: 6
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.22
- f_number: 1.75
- half_field_deg: 58
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system
comprising six lenses, image capturing unit and electronic device". It has 6 elements and 12
aspheric surfaces. The focal length is 3.22 mm at f/1.75, with a half field of 58 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.2762 | 1.28 | 1.594 / 26 | element 1, asphere |
| 2 | 32.8196 | 2.092 | air | asphere |
| 3 | infinity | 0.162 | air | stop |
| 4 | -24.3902 | 1.106 | 1.526 / 56 | element 2, asphere |
| 5 | -3.1997 | 0.05 | air | asphere |
| 6 | -5.4101 | 0.35 | 1.616 / 23.5 | element 3, asphere |
| 7 | -18.8068 | 0.317 | air | asphere |
| 8 | 28.3942 | 2.495 | 1.54 / 44.8 | element 4, asphere |
| 9 | 6.6145 | 0.082 | air | asphere |
| 10 | 3.8137 | 2.5 | 1.526 / 56 | element 5, asphere |
| 11 | -2.6788 | -1.407 | air | asphere |
| 12 | infinity | 1.457 | air |  |
| 13 | 2.6202 | 1.02 | 1.616 / 23.5 | element 6, asphere |
| 14 | 1.5703 | 2.71 | air | asphere |
| 15 | infinity | 0.4 | 1.508 / 64.2 |  |
| 16 | infinity | 0.141 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.654228 | 2.54296E-02 | -3.75318E-03 | 5.34299E-04 | -5.50008E-05 | 3.75453E-06 | -1.48602E-07 | 2.5916E-09 |
| 2 | -23.4265 | 2.98649E-02 | -2.10384E-03 | 1.4205E-04 | 5.67497E-05 | -5.42727E-06 | 1.7029E-07 | 0 |
| 4 | 85.5887 | 1.30502E-03 | -2.12153E-03 | 9.07389E-04 | -8.06477E-04 | 0 | 0 | 0 |
| 5 | -1.7973 | -2.62556E-02 | 3.64925E-03 | -1.2059E-03 | -4.03704E-04 | 8.16994E-05 | 0 | 0 |
| 6 | -13.1415 | -5.02004E-02 | 1.30285E-02 | -1.53155E-03 | -8.71984E-04 | 2.37606E-04 | 0 | 0 |
| 7 | -90 | -3.38448E-02 | 1.63523E-02 | -3.05155E-03 | 2.53406E-04 | -5.74659E-06 | 0 | 0 |
| 8 | 90 | -2.31486E-02 | 8.8016E-03 | -1.50163E-03 | 1.2972E-04 | -4.66943E-06 | 0 | 0 |
| 9 | 2.68325 | -9.46858E-02 | 2.73989E-02 | -5.65656E-03 | 7.71308E-04 | -6.76072E-05 | 3.43175E-06 | -7.6195E-08 |
| 10 | -0.935733 | -7.44584E-02 | 2.32469E-02 | -4.57407E-03 | 5.76565E-04 | -4.57832E-05 | 2.05531E-06 | -3.91664E-08 |
| 11 | -0.527807 | 2.74534E-02 | -5.09552E-03 | 9.11259E-04 | -1.13051E-04 | 8.90665E-06 | -4.01631E-07 | 8.18709E-09 |
| 13 | -1.76444 | -9.98184E-03 | 1.68722E-03 | -4.61794E-04 | 6.33901E-05 | -5.16194E-06 | 2.52841E-07 | -5.5056E-09 |
| 14 | -3.14638 | 2.38086E-03 | 1.11882E-04 | -3.45109E-04 | 7.36637E-05 | -7.46123E-06 | 3.79666E-07 | -7.76285E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.22 | mm | 0.0129 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.56 | mm | 0.0605 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.88 | mm | 0.055 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.45 | mm | 0.0996 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -16.64 | mm | 0.133 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.45 | mm | 0.0276 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -10.1 | mm | 0.0808 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
