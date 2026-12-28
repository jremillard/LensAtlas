# Camera lens, 6 elements, 6.5 mm, f/2.6

- lens: US9986157B2/embodiment-4
- source: US9986157B2
- example: Embodiment 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.5
- f_number: 2.6
- half_field_deg: 25.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging optical system, camera apparatus and
stereo camera apparatus". It has 6 elements with spherical surfaces only. The focal length is 6.5 mm
at f/2.6, with a half field of 25.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.98 | 1.55 | 1.5276 / 61.2 | element 1 |
| 2 | 4.91 | 2.44 | air |  |
| 3 | -9.45 | 2.21 | 1.744 / 44.9 | element 2 |
| 4 | -8.49 | 5.5 | air |  |
| 5 | 5.6 | 1.97 | 1.6208 / 60.3 | element 3 |
| 6 | -16.96 | 1.57 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | -4.78 | 1.47 | 1.7418 / 28.1 | element 4 |
| 9 | 7.93 | 0.3 | air |  |
| 10 | 100 | 1.48 | 1.6813 / 50.9 | element 5 |
| 11 | -6.66 | 0.1 | air |  |
| 12 | 13.86 | 1.55 | 1.6204 / 60.3 | element 6 |
| 13 | -12.17 | 2.74 | air |  |
| 14 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 15 | infinity | 3 | air |  |
| 16 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
