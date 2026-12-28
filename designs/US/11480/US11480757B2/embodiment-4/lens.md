# Telephoto lens, 3 elements, 27.76 mm, f/3.34

- lens: US11480757B2/embodiment-4
- source: US11480757B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.76
- f_number: 3.34
- half_field_deg: 5.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, imaging
apparatus and electronic device". It has 3 elements and 4 aspheric surfaces. The focal length is
27.76 mm at f/3.34, with a half field of 5.3 degrees.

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
- Half field: 5.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.362 | 1.591 | 1.566 / 37.4 | element 1, asphere |
| 2 | -22.269 | 0.04 | air | asphere |
| 3 | 4.328 | 1.001 | 1.614 / 26 | element 2, asphere |
| 4 | 2.345 | 1.564 | air | asphere |
| 5 | -434.783 | 1.063 | 1.804 / 46.6 | element 3 |
| 6 | -15.421 | -0.411 | air |  |
| 7 | infinity | 5.411 | air | stop |
| 8 | infinity | 13.007 | 1.772 / 49.6 |  |
| 9 | infinity | 1 | air |  |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 9.561 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.0017 | 2.0339E-03 | -1.2045E-04 | -1.9495E-06 | 1.724E-06 | -1.7902E-07 | 7.8405E-09 | -1.2366E-10 |
| 2 | 0 | 6.1213E-03 | -8.6629E-04 | 8.7635E-05 | -2.8844E-06 | -2.3725E-07 | 2.2096E-08 | -4.9257E-10 |
| 3 | 0 | -1.1716E-02 | 3.1492E-04 | 1.2313E-05 | 2.3541E-06 | -7.185E-07 | 4.987E-08 | -1.1492E-09 |
| 4 | -1 | -2.0518E-02 | 2.4736E-03 | -2.7246E-04 | 2.7648E-05 | -2.1828E-06 | 1.0406E-07 | -2.1139E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.76 | mm | 0.111 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.52 | mm | 0.108 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.32 | mm | 0.0826 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.86 | mm | 0.159 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
