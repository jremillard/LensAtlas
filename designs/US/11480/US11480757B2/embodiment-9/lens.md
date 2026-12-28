# Telephoto lens, 3 elements, 28.24 mm, f/3.53

- lens: US11480757B2/embodiment-9
- source: US11480757B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: telephoto lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.24
- f_number: 3.53
- half_field_deg: 5.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, imaging
apparatus and electronic device". It has 3 elements and 6 aspheric surfaces. The focal length is
28.24 mm at f/3.53, with a half field of 5.2 degrees.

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
| 1 | 6.79 | 1.674 | 1.582 / 30.2 | element 1, asphere |
| 2 | 55.164 | 0.04 | air | asphere |
| 3 | 4.574 | 0.64 | 1.679 / 18.4 | element 2, asphere |
| 4 | 2.723 | 1.481 | air | asphere |
| 5 | -202.84 | 0.972 | 1.614 / 26 | element 3, asphere |
| 6 | -15.151 | 0.03 | air | asphere |
| 7 | infinity | 5.03 | air | stop |
| 8 | infinity | 13.007 | 1.772 / 49.6 |  |
| 9 | infinity | 1 | air |  |
| 10 | infinity | 0.11 | 1.517 / 64.2 |  |
| 11 | infinity | 9.611 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.38628 | 2.6679E-06 | -5.505E-04 | 1.217E-04 | -1.1692E-05 | 6.439E-07 | -1.9819E-08 | 2.6713E-10 |
| 2 | 99 | -9.317E-03 | 2.7396E-03 | -3.6409E-04 | 2.9968E-05 | -1.4241E-06 | 3.0609E-08 | -1.3574E-10 |
| 3 | -1.5599 | -1.4542E-02 | 4.3163E-03 | -6.7762E-04 | 5.2077E-05 | -1.5622E-06 | -2.5489E-08 | 1.8544E-09 |
| 4 | -0.76745 | -8.2576E-03 | 2.8643E-03 | -7.8998E-04 | 9.634E-05 | -5.7642E-06 | 1.2917E-07 | 5.0613E-10 |
| 5 | -99 | 2.2779E-03 | 2.3789E-04 | -2.1469E-04 | 4.8942E-05 | -5.9143E-06 | 3.5384E-07 | -7.9962E-09 |
| 6 | 17.44 | 1.4425E-03 | -1.4489E-04 | -4.5368E-05 | 1.7958E-05 | -2.4134E-06 | 1.4296E-07 | -2.6043E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.24 | mm | 0.113 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.13 | mm | 0.105 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.52 | mm | 0.0922 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 26.63 | mm | 0.213 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
