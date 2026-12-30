# Camera lens, 9 elements, 28.5 mm, f/1.9

- lens: US4099849A/table-iv
- source: US4099849A
- example: Table IV in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.5
- f_number: 1.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Vivitar Corporation from the patent "Wide angle objective". It has 9 elements with
spherical surfaces only. The focal length is 28.5 mm at f/1.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 7.18 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 155.101 | 4.16 | 1.562 / 58.52 | element 1 |
| 2 | -541.744 | 0.3 | air |  |
| 3 | 29.242 | 3 | 1.487 / 70.4 | element 2 |
| 4 | 13.031 | 12.759 | air |  |
| 5 | 22.898 | 2 | 1.8 / 42.3 | element 3 |
| 6 | 15.52 | 8.692 | air |  |
| 7 | 48.249 | 3.2 | 1.785 / 25.7 | element 4 |
| 8 | -70.561 | 1.967 | air |  |
| 9 | -24.204 | 2.164 | 1.805 / 25.5 | element 5 |
| 10 | -1430.264 | 0.844 | air |  |
| 11 | -94.529 | 5.504 | 1.8 / 42.3 | element 6 |
| 12 | -19.767 | 3.55 | air |  |
| 13 | 45.215 | 2.58 | 1.847 / 23.8 | element 7 |
| 14 | 29.179 | 1.7 | air |  |
| 15 | 70.687 | 8 | 1.743 / 49.2 | element 8 |
| 16 | -19.969 | 2.7 | 1.847 / 23.8 | element 9 |
| 17 | -44.577 | 40.27768 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.5 | mm | 0.14 | printed | Table IV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the picture size 24 x 36 mm.
- The image distance is printed as 39.68 mm. From the table it is 40.28 mm; no single misprint
  explains this. The calculated value is used.
- The calculated focal length is 28.38 mm.
- The table is for an object at infinity. For an object at 174.7 mm the space after surface 12 is
  1.028 mm and the image distance is 44.34 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
