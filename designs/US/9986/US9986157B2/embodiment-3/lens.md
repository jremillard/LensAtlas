# Camera lens, 6 elements, 6.2 mm, f/2.8

- lens: US9986157B2/embodiment-3
- source: US9986157B2
- example: Embodiment 3, TABLE-US-00003 in text.md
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
| 1 | 24.78 | 1.6 | 1.5395 / 65.5 | element 1 |
| 2 | 5.07 | 3.54 | air |  |
| 3 | -13.7 | 2.3 | 1.6944 / 30.5 | element 2 |
| 4 | -8.7 | 5.02 | air |  |
| 5 | 4.56 | 2 | 1.5002 / 66.1 | element 3 |
| 6 | -9.58 | 0.25 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | -4.48 | 1.5 | 1.7552 / 27.6 | element 4 |
| 9 | 7.2 | 0.7 | air |  |
| 10 | -91.89 | 1.5 | 1.7318 / 45.8 | element 5 |
| 11 | -5.06 | 0.2 | air |  |
| 12 | 7.72 | 1.5 | 1.6408 / 56.6 | element 6 |
| 13 | 25 | 2.22 | air |  |
| 14 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 15 | infinity | 3 | air |  |
| 16 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
