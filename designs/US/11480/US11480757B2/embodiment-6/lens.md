# Telephoto lens, 3 elements, 28.15 mm, f/3.45

- lens: US11480757B2/embodiment-6
- source: US11480757B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.15
- f_number: 3.45
- half_field_deg: 5.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, imaging
apparatus and electronic device". It has 3 elements and 4 aspheric surfaces. The focal length is
28.15 mm at f/3.45, with a half field of 5.2 degrees.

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
- Half field: 5.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.324 | 1.596 | 1.566 / 37.4 | element 1, asphere |
| 2 | -183.194 | 0.05 | air | asphere |
| 3 | 9.342 | 1.341 | 1.614 / 26 | element 2, asphere |
| 4 | 3.724 | 1.239 | air | asphere |
| 5 | 121.31 | 0.997 | 1.804 / 46.6 | element 3 |
| 6 | -19.961 | -0.293 | air |  |
| 7 | infinity | 5.343 | air | stop |
| 8 | infinity | 13.007 | 1.772 / 49.6 |  |
| 9 | infinity | 1 | air |  |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 9.539 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.13564 | 4.5994E-04 | -1.5359E-04 | 3.1068E-05 | -3.6329E-06 | 2.4551E-07 | -9.1047E-09 | 1.3982E-10 |
| 2 | 0 | -2.6639E-03 | 7.5882E-04 | -7.741E-05 | 3.747E-06 | -4.7394E-08 | -3.12E-09 | 1.0018E-10 |
| 3 | 0 | -7.5803E-03 | 1.1295E-03 | -1.0125E-04 | 4.6834E-06 | -5.8517E-08 | -3.3361E-09 | 1.055E-10 |
| 4 | -0.60035 | -6.6997E-03 | 4.7724E-04 | -1.9961E-05 | -1.5069E-06 | 2.5552E-07 | -1.3376E-08 | 2.5309E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.15 | mm | 0.113 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 14.11 | mm | 0.113 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.1 | mm | 0.0888 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 21.39 | mm | 0.171 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
