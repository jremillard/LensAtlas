# Microscope objective, 9 elements, 21 mm, f/1.3125

- lens: US12736792B2/embodiment-3
- source: US12736792B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21
- f_number: 1.3125
- half_field_deg: 4.11
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Microscope objective
lens". It has 9 elements with spherical surfaces only. The focal length is 21 mm at f/1.31, with a
half field of 4.11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.11 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -9.468 | air | stop in the patent, stop |
| 2 | -15.262 | 1.253 | 1.618 / 63.41 | 1 in the patent, element 1 |
| 3 | 21.128 | 1.363 | 2.0007 / 25.43 | element 2 |
| 4 | 71.236 | 7.262 | air |  |
| 5 | -45.197 | 15.331 | 1.883 / 40.85 | element 3 |
| 6 | -28.901 | 0.1 | air |  |
| 7 | -284.756 | 2.506 | 1.8501 / 30.06 | element 4 |
| 8 | 40.447 | 0 | air |  |
| 9 | 40.447 | 5.194 | 1.5928 / 68.34 | element 5 |
| 10 | -51.991 | 4.845 | air |  |
| 11 | 28.309 | 10.5 | 1.4378 / 94.52 | element 6 |
| 12 | -38.266 | 0 | air |  |
| 13 | -38.266 | 1 | 1.8467 / 23.79 | element 7 |
| 14 | 30.414 | 0 | air |  |
| 15 | 30.414 | 2.654 | 1.4565 / 90.47 | element 8 |
| 16 | -58.062 | 0.313 | air |  |
| 17 | 28.951 | 5.957 | 1.946 / 17.94 | element 9 |
| 18 | 144.673 | 32.725 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21 | mm | 0.084 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 4.11 deg | 1.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, number of surfaces.
- R2/R3 is a cemented interface (d2 = 0.000); it is stored as one surface, because as a
  zero-thickness air gap the marginal ray at F/1.31 is totally reflected.
