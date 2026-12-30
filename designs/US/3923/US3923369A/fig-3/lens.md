# Camera lens, 10 elements, 1 mm, f/2

- lens: US3923369A/fig-3
- source: US3923369A
- example: Table of FIG. 3 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Retrofocus type of objective
lens". It has 10 elements with spherical surfaces only. The focal length is 1 mm at f/2, with a half
field of 36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.0582 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.7193 | 0.0972 | 1.6 / 64.1 | element 1 |
| 2 | 0.9414 | 0.2754 | air |  |
| 3 | 2.7507 | 0.1441 | 1.6727 / 32.2 | element 2 |
| 4 | -6.7893 | 0.07 | air |  |
| 5 | 0.9556 | 0.0959 | 1.666 / 47.9 | element 3 |
| 6 | 0.494 | 0.3309 | air |  |
| 7 | 1.1975 | 0.05872 | 1.72 / 50.3 | element 4 |
| 8 | 4.8112 | 0.056 | air |  |
| 9 | 12.8403 | 0.2003 | 1.72 / 50.3 | element 5 |
| 10 | -0.5629 | 0.1612 | 1.5569 / 48.5 | element 6 |
| 11 | -2.1787 | 0.1164 | air |  |
| 12 | -1.3579 | 0.1097 | 1.62 / 36.3 | element 7 |
| 13 | -0.8693 | 0.0861 | air |  |
| 14 | -0.7301 | 0.1064 | 1.8051 / 25.4 | element 8 |
| 15 | 2.3288 | 0.0855 | air |  |
| 16 | -1.427 | 0.1007 | 1.757 / 47.9 | element 9 |
| 17 | -0.7319 | 0.0067 | air |  |
| 18 | 3.6906 | 0.18 | 1.705 / 54.8 | element 10 |
| 19 | -1.2175 | 1.31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table of FIG. 3 in text.md |
| bf | paraxial focus from the last surface |  | 1.31 | mm | 0.006 | printed | Table of FIG. 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1.
- Stop: the diaphragm lies in the space d11; its exact place is not printed.
- For close objects the spaces d8 and d17 change.
- The table was read by an AI from the text of the patent and traced before it was taken.
