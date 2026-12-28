# Infrared lens, 3 elements, 2.36 mm, f/2.4

- lens: US9341815B1/embodiment-7
- source: US9341815B1
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: infrared lens
- elements: 3
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.36
- f_number: 2.4
- half_field_deg: 28.6
- wavelength_um: 0.81
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 3 elements and 6 aspheric surfaces. The focal length
is 2.36 mm at f/2.4, with a half field of 28.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.81 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.51 | 0.85 | 1.57 / 30.2 | element 1, asphere |
| 2 | -5.516 | 0.02 | air | asphere |
| 3 | infinity | 0.391 | air | stop |
| 4 | -0.885 | 0.408 | 1.57 / 30.2 | element 2, asphere |
| 5 | -0.497 | 0.035 | air | asphere |
| 6 | 29.27 | 0.3 | 1.57 / 30.2 | element 3, asphere |
| 7 | 0.719 | 0.4 | air | asphere |
| 8 | infinity | 0.21 | 1.511 / 64.2 |  |
| 9 | infinity | 0.468 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.3078 | -9.8572E-02 | 5.1387E-02 | -2.6114E-01 | 8.8374E-02 | 0 | 0 | 0 |
| 2 | 2.8399 | -1.5837E-01 | -1.1279E+00 | 7.0505E+00 | -1.3679E+01 | 0 | 0 | 0 |
| 4 | -3.2032 | -6.9751E-01 | -5.4653E+00 | 7.3725E+01 | -3.6506E+02 | 1.1721E+03 | -1.7678E+03 | 0 |
| 5 | -5.5086 | -4.5776E+00 | 3.6716E+01 | -1.8716E+02 | 5.7319E+02 | -8.6214E+02 | 4.8177E+02 | 0 |
| 6 | 90 | -3.4541E+00 | 2.6975E+01 | -1.3154E+02 | 3.9706E+02 | -7.0866E+02 | 6.8456E+02 | -2.7542E+02 |
| 7 | -12.226 | -9.7885E-01 | 2.9724E+00 | -6.529E+00 | 8.0341E+00 | -4.2567E+00 | -4.864E-01 | 9.7757E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.36 | mm | 0.00944 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.17 | mm | 0.0174 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.44 | mm | 0.0115 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.3 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
