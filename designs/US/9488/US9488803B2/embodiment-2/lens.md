# Miniature camera lens, 6 elements, 2.88 mm, f/2.35

- lens: US9488803B2/embodiment-2
- source: US9488803B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 2.35
- half_field_deg: 42.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens system".
It has 6 elements and 12 aspheric surfaces. The focal length is 2.88 mm at f/2.35, with a half field
of 42.6 degrees.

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
- Half field: 42.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.333 | 0.347 | 1.544 / 55.9 | element 1, asphere |
| 2 | 3.939 | 0.083 | air | asphere |
| 3 | infinity | 0.014 | air | stop |
| 4 | 2.689 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.713 | 0.178 | air | asphere |
| 6 | 5.719 | 0.618 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.667 | 0.278 | air | asphere |
| 8 | -0.802 | 0.327 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.78 | 0.04 | air | asphere |
| 10 | 3.039 | 0.967 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.766 | 0.054 | air | asphere |
| 12 | 3.038 | 0.353 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.572 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.328 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.1432 | 2.4516E-02 | 2.249E-01 | -4.5625E-01 | 1.5998E-01 | 9.5445E-01 | -1.1811E+00 |
| 2 | -23.615 | -4.5646E-02 | 2.7998E-01 | -9.2979E-02 | -1.2815E+00 | 6.6948E-01 | -3.4243E-01 |
| 4 | -3.1613 | -3.634E-01 | 5.4276E-01 | -1.0084E+00 | 2.9526E-01 | 1.4432E-02 | -1.9141E+00 |
| 5 | -3.104 | -3.4957E-01 | 2.9498E-01 | -1.8866E-01 | -5.4625E-01 | 6.9967E-01 | 1.1117E-01 |
| 6 | -18.911 | -1.5978E-01 | 1.9181E-02 | 1.482E-02 | -1.9173E-01 | -1.091E-01 | 2.0918E-01 |
| 7 | 3 | -8.823E-02 | -1.6167E-01 | 7.9986E-03 | -1.404E-02 | -7.2931E-03 | -2.0349E-02 |
| 8 | -1.223 | 3.0206E-01 | -9.2088E-01 | 1.1189E+00 | -9.2264E-01 | 6.1715E-01 | -1.7102E-01 |
| 9 | -2.1117 | 1.1349E-01 | -2.8585E-01 | 3.226E-01 | -2.4528E-01 | 1.3241E-01 | -3.0569E-02 |
| 10 | -0.20257 | -1.634E-01 | 1.4228E-01 | -9.0979E-02 | 1.4952E-02 | -1.2856E-04 | 3.4923E-04 |
| 11 | -5.2017 | -5.0767E-02 | -1.8256E-02 | 1.0162E-01 | -8.5942E-02 | 2.6297E-02 | -2.4964E-03 |
| 12 | -14.581 | -1.5511E-01 | 3.987E-02 | -5.8713E-03 | 5.8716E-04 | 1.7939E-04 | -3.794E-05 |
| 13 | -4.2152 | -8.2194E-02 | 2.4293E-02 | -6.2126E-03 | 1.1026E-03 | -1.2273E-04 | 6.4882E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.77 | mm | 0.0782 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 97.03 | mm | 0.776 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.43 | mm | 0.0274 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.62 | mm | 0.021 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.24 | mm | 0.00992 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.36 | mm | 0.0109 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
