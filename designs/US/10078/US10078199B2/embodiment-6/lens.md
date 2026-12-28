# Miniature camera lens, 7 elements, 3.225 mm, f/1.2

- lens: US10078199B2/embodiment-6
- source: US10078199B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.225
- f_number: 1.2
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 3.225 mm at
f/1.2, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.58880613 | 2.952 | 1.65 / 21.4 | element 1, asphere |
| 2 | 15.14660988 | 2.502 | air | asphere |
| 3 | -17.11787985 | 1.612 | 1.565 / 58 | element 2, asphere |
| 4 | 5.645899166 | 2.806 | air | asphere |
| 5 | 16.69069701 | 15.648 | 1.661 / 20.4 | element 3, asphere |
| 6 | 21.01131228 | 0.641 | air | asphere |
| 7 | infinity | -0.591 | air | stop |
| 8 | 8.404304679 | 6.204 | 1.565 / 58 | element 4, asphere |
| 9 | -4.888053033 | 0.613 | air | asphere |
| 10 | 5.460121639 | 1.769 | 1.65 / 21.4 | element 5, asphere |
| 11 | 2.470128306 | 1.943 | air | asphere |
| 12 | 4.30623506 | 4.191 | 1.565 / 58 | element 6, asphere |
| 13 | -15.16595146 | 0.155 | air | asphere |
| 14 | 2.880757944 | 0.378 | 1.514 / 56.8 | element 7, asphere |
| 15 | 2.57958575 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.425 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 2.776147 | 1.688104E-05 | 2.68588E-07 | -1.679031E-09 | 6.312778E-11 |
| 2 | 1.599258 | -1.418257E-04 | 1.235113E-06 | 2.031855E-08 | 1.57849E-09 |
| 3 | -29.82399 | 2.001343E-04 | 1.441778E-06 | 2.734199E-09 | -8.158221E-10 |
| 4 | -0.224443 | 1.815472E-04 | 1.198923E-05 | 3.946013E-07 | -3.051636E-08 |
| 5 | -17.53687 | 8.46032E-05 | 6.199292E-06 | 1.825169E-07 | 4.04796E-10 |
| 6 | 26.63775 | -5.026247E-05 | 9.789832E-06 | 6.379291E-07 | -9.661097E-08 |
| 8 | 0.1794173 | -2.383244E-05 | 3.782462E-06 | -5.444996E-07 | -3.048912E-08 |
| 9 | -4.256436 | -3.925841E-04 | -4.322887E-05 | 1.395285E-06 | -3.412319E-08 |
| 10 | -5.841253 | 2.775979E-04 | -1.378717E-04 | 1.709216E-06 | -1.144929E-07 |
| 11 | -2.519374 | -6.338307E-04 | -2.570564E-05 | -1.341494E-05 | 5.416232E-07 |
| 12 | -0.04118244 | -7.128102E-04 | 5.104818E-05 | 2.660298E-07 | -4.899592E-08 |
| 13 | 25.73948 | 3.592396E-03 | 1.40851E-03 | -2.338729E-04 | 2.545661E-05 |
| 14 | -4.682504 | -5.156569E-05 | -1.831122E-03 | -3.307368E-06 | 1.13734E-05 |
| 15 | -1.628285 | -1.385546E-02 | -6.329142E-04 | -1.461514E-04 | 2.136023E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2255 | mm | 0.0129 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -94.609 | mm | 0.757 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.304 | mm | 0.0584 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 49.708 | mm | 0.398 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.56 | mm | 0.0525 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.987 | mm | 0.0719 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.417 | mm | 0.0513 | printed | TABLE-US-00019 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -83.462 | mm | 0.668 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 50.2996): printed focal lengths are computed at the
  555 nm reference wavelength; the table's V=20.4 index is a d-line value (+0.006 at 555 nm
  reproduces the print).
