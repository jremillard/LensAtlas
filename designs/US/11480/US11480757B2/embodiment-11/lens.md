# Telephoto lens, 3 elements, 28.21 mm, f/3.53

- lens: US11480757B2/embodiment-11
- source: US11480757B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.21
- f_number: 3.53
- half_field_deg: 5.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, imaging
apparatus and electronic device". It has 3 elements and 4 aspheric surfaces. The focal length is
28.21 mm at f/3.53, with a half field of 5.1 degrees.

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
- Half field: 5.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.264 | 0.914 | 1.544 / 56 | element 1, asphere |
| 2 | 10.084 | 0.309 | air | asphere |
| 3 | 5.979 | 1.454 | 1.66 / 20.4 | element 2, asphere |
| 4 | 4.051 | 1.11 | air | asphere |
| 5 | 17.61 | 1.1 | 1.804 / 46.6 | element 3 |
| 6 | -131.344 | -0.042 | air |  |
| 7 | infinity | 5.042 | air | stop |
| 8 | infinity | 13.007 | 1.772 / 49.6 |  |
| 9 | infinity | 1 | air |  |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 9.838 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.97051 | -1.9165E-04 | -1.7569E-05 | 3.3337E-06 | -1.3219E-08 | -4.2735E-08 | 3.2954E-09 | -7.5405E-11 |
| 2 | 0 | -1.9884E-03 | 5.1766E-04 | -8.2833E-05 | 8.1467E-06 | -5.0992E-07 | 1.8528E-08 | -2.9476E-10 |
| 3 | 0 | -2.576E-03 | 5.8983E-04 | -1.0164E-04 | 1.0095E-05 | -5.9833E-07 | 1.9829E-08 | -2.8554E-10 |
| 4 | 0 | -2.7321E-03 | 2.2602E-04 | -6.9616E-05 | 9.3202E-06 | -8.0583E-07 | 3.954E-08 | -9.1013E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.21 | mm | 0.113 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 42.84 | mm | 0.343 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -27.19 | mm | 0.218 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.38 | mm | 0.155 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
