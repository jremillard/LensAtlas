# Camera lens, 6 elements, 6.2 mm, f/2.8

- lens: US9986157B2/embodiment-1
- source: US9986157B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.2
- f_number: 2.8
- half_field_deg: 26.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging optical system, camera apparatus and
stereo camera apparatus". It has 6 elements with spherical surfaces only. The focal length is 6.2 mm
at f/2.8, with a half field of 26.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.53 | 2.45 | 1.7148 / 47.3 | element 1 |
| 2 | 5.13 | 2.52 | air |  |
| 3 | -13.72 | 2.5 | 1.7552 / 27.6 | element 2 |
| 4 | -8.7 | 4.34 | air |  |
| 5 | 5.41 | 2.04 | 1.5646 / 61.6 | element 3 |
| 6 | -10.63 | 0.27 | air |  |
| 7 | infinity | 1.04 | air | stop |
| 8 | -5.04 | 1.53 | 1.7187 / 29.2 | element 4 |
| 9 | 7.67 | 0.36 | air |  |
| 10 | -51.17 | 1.37 | 1.6167 / 60.5 | element 5 |
| 11 | -5.64 | 0.2 | air |  |
| 12 | 18.39 | 1.53 | 1.6264 / 59.1 | element 6 |
| 13 | -11.56 | 7.28 | air |  |
| 14 | infinity | 0.4 | 1.5163 / 64.1 |  |
| 15 | infinity | 0.15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
