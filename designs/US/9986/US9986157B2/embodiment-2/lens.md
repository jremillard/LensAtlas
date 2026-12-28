# Camera lens, 6 elements, 6 mm, f/2.6

- lens: US9986157B2/embodiment-2
- source: US9986157B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 2.6
- half_field_deg: 27
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging optical system, camera apparatus and
stereo camera apparatus". It has 6 elements with spherical surfaces only. The focal length is 6 mm
at f/2.6, with a half field of 27 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.98 | 1.55 | 1.6204 / 60.3 | element 1 |
| 2 | 4.91 | 2.44 | air |  |
| 3 | -12.59 | 2.21 | 1.7519 / 31 | element 2 |
| 4 | -8.87 | 4.28 | air |  |
| 5 | 5.21 | 1.97 | 1.6204 / 60.3 | element 3 |
| 6 | -12.14 | 0.73 | air |  |
| 7 | infinity | 0.56 | air | stop |
| 8 | -5.12 | 1.47 | 1.7552 / 27.6 | element 4 |
| 9 | 7.04 | 0.26 | air |  |
| 10 | -35.76 | 1.45 | 1.7138 / 47.4 | element 5 |
| 11 | -5.95 | 0.1 | air |  |
| 12 | 13.86 | 1.55 | 1.6353 / 57.5 | element 6 |
| 13 | -12.17 | 2.37 | air |  |
| 14 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 15 | infinity | 3 | air |  |
| 16 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
