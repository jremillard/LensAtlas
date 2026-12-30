# Camera lens, 14 elements, 392.8801 mm, f/5.7

- lens: US6618197B1/example-3
- source: US6618197B1
- example: Example 3 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392.8801
- f_number: 5.7
- half_field_deg: 3.15
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Image stabilizing system". It has 14
elements with spherical surfaces only. The focal length is 392.8801 mm at f/5.7, with a half field
of 3.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.613 | 9.2 | 1.48749 / 70.2 | element 1 |
| 2 | -219.056 | 1 | air |  |
| 3 | 108.295 | 6.5 | 1.43875 / 95 | element 2 |
| 4 | 970.501 | 2.5 | air |  |
| 5 | -297.101 | 3.7 | 1.7859 / 44.2 | element 3 |
| 6 | 192.71 | 52.5 | air |  |
| 7 | 73.951 | 6 | 1.497 / 81.6 | element 4 |
| 8 | 1533.077 | 0.3 | air |  |
| 9 | 68.549 | 3.5 | 1.60311 / 60.7 | element 5 |
| 10 | 46.086 | 27.5 | air |  |
| 11 | 232.876 | 2.6 | 1.80518 / 25.4 | element 6 |
| 12 | -1202.204 | 2 | 1.6968 / 55.5 | element 7 |
| 13 | 72.946 | 35 | air |  |
| 14 | 47.733 | 1.7 | 1.84666 / 23.9 | element 8 |
| 15 | 31.099 | 6 | 1.51823 / 59 | element 9 |
| 16 | 6263.704 | 7 | air |  |
| 17 | 83.176 | 3.5 | 1.84666 / 23.8 | element 10 |
| 18 | -116.282 | 1.5 | 1.6968 / 55.5 | element 11 |
| 19 | 32.865 | 4.7 | air |  |
| 20 | -63.126 | 1.5 | 1.7725 / 49.6 | element 12 |
| 21 | 130.872 | 2 | air |  |
| 22 | 65.786 | 8 | 1.6968 / 55.5 | element 13 |
| 23 | -35.032 | 1.8 | 1.834 / 37.2 | element 14 |
| 24 | -82.833 | 110.0116 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392.88007 | mm | 1.57 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- D7 is printed as "=0 6.00" and read as 6.00, as in the other examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
