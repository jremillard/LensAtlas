# Miniature camera lens, 3 elements, 3.561 mm, f/1

- lens: US10007087B2/embodiment-4
- source: US10007087B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.561
- f_number: 1
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 3.561 mm at
f/1, with a half field of 32.5 degrees.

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
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.771079733 | 8 | 1.661 / 20.4 | element 1, asphere |
| 2 | 2.285277844 | 9.861 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 12.23230388 | 5.162 | 1.565 / 58 | element 2, asphere |
| 5 | -6.68553245 | 1.487 | air | asphere |
| 6 | 3.148119285 | 4.059 | 1.565 / 58 | element 3, asphere |
| 7 | -7.977826284 | 0.45 | air | asphere |
| 8 | infinity | 0.85 | 1.517 / 64.13 |  |
| 9 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.4601079 | 1.342732E-06 | 1.341831E-06 | 3.379029E-08 | -4.453782E-10 |
| 2 | -1.013778 | 1.28773E-03 | 8.779448E-04 | -6.194228E-05 | 1.906671E-06 |
| 4 | -3.164093 | -2.774738E-03 | -5.294422E-04 | 9.450076E-05 | -1.45191E-05 |
| 5 | 1.981918 | -6.109795E-03 | 6.966166E-04 | -5.164368E-05 | 1.756319E-06 |
| 6 | -4.089028 | 6.555851E-03 | -6.57612E-04 | 4.888218E-05 | -2.427845E-06 |
| 7 | 3.866888 | 2.171782E-02 | -3.053274E-03 | 1.629365E-04 | -2.279936E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56137 | mm | 0.0142 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -18.05 | mm | 0.144 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.46 | mm | 0.0677 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.59 | mm | 0.0367 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.5 deg | 2.5 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, distance to the image.
