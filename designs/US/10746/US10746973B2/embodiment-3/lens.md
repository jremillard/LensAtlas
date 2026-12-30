# Camera lens, 6 elements, 3.97731 mm, f/1.8

- lens: US10746973B2/embodiment-3
- source: US10746973B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.97731
- f_number: 1.8
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system having six lenses, visible light image plane, and infrared light image plane". It
has 6 elements with spherical surfaces only. The focal length is 3.97731 mm at f/1.8, with a half
field of 80 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.18357163 | 2 | 2.002 / 19.32 | element 1 |
| 2 | 3.484707507 | 3.494 | air |  |
| 3 | 708.6396095 | 6.421 | 2.002 / 19.32 | element 2 |
| 4 | -85.99235034 | 0.2 | air |  |
| 5 | infinity | 0.316 | air |  |
| 6 | -30.86236047 | 3.07 | 1.497 / 81.56 | element 3 |
| 7 | -6.871888888 | 0.2 | air |  |
| 8 | 24.4653824 | 3.623 | 1.497 / 81.56 | element 4 |
| 9 | -13.47371476 | 0.2 | air |  |
| 10 | 11.67742237 | 3.812 | 1.806 / 33.27 | element 5 |
| 11 | -67.22912907 | 0.855 | air |  |
| 12 | -17.27056372 | 8.61 | 2.002 / 19.32 | element 6 |
| 13 | -50.79940648 | 0.2 | air |  |
| 14 | infinity | 1.2 | 1.517 / 64.13 |  |
| 15 | infinity | 0.803 | air |  |
| 16 | infinity | -0.001 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.97731 | mm | 0.056 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 3.941 mm and the patent prints 3.97731. The cause is not known; real
  rays focus sharply at the printed image plane. The tolerance of the expected value is wide enough
  for this.
- The F-number and the field were added in the second check from the text of the patent.
- The stop was added in the second check from the text of the patent. The table marks surface 5 as
  the stop.
