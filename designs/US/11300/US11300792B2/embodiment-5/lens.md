# Camera lens, 5 elements, 16.9 mm, f/2.25

- lens: US11300792B2/embodiment-5
- source: US11300792B2
- example: Embodiment 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.9
- f_number: 2.25
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Shenzhen Nade Optical Co., Ltd from the patent "Eyepiece optical system and
head-mounted display". It has 5 elements with spherical surfaces only. The focal length is 16.9 mm
at f/2.25, with a half field of 22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 15 | air | stop in the patent, stop |
| 2 | 16.847 | 4.773 | 1.734 / 51.494 | 1 in the patent, element 1 |
| 3 | -64.779 | 0.1789 | air | 2 in the patent |
| 4 | 12.51 | 3.42 | 1.631 / 23.416 | 3 in the patent, element 2 |
| 5 | 5.116 | 2.783 | air | 4 in the patent |
| 6 | 14.5 | 6.3713 | 1.622 / 53.199 | 5 in the patent, element 3 |
| 7 | -50.44 | 0.3346 | air | 6 in the patent |
| 8 | 18.867 | 4.39 | 1.4565 / 90.2697 | 7 in the patent, element 4 |
| 9 | -19.97 | 0.103 | air | 8 in the patent |
| 10 | 9.3285 | 1.497 | 1.6497 / 21.45 | 9 in the patent, element 5 |
| 11 | 5.1716 | 3.1349 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.9 | mm | 0.0676 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  number of surfaces.
- Eyepiece traced from the eye side; the stop is the virtual pupil of 7.5 mm diameter, 15 mm in
  front of the first surface (F/2.25 follows from it). The patent calls several surfaces aspheric
  but prints no coefficients for this embodiment, so they are spheres here and rays at larger field
  angles are lost.
