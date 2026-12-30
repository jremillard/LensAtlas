# Camera lens, 8 elements, 28.7 mm, f/2

- lens: US4099849A/table-iii
- source: US4099849A
- example: Table III in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.7
- f_number: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Vivitar Corporation from the patent "Wide angle objective". It has 8 elements with
spherical surfaces only. The focal length is 28.7 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 10.79 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.897 | 2.435 | 1.52 / 65.6 | element 1 |
| 2 | 19.832 | 8.5 | air |  |
| 3 | -111.18 | 5.835 | 1.802 / 47.5 | element 2 |
| 4 | -55.111 | 4 | air |  |
| 5 | 17.557 | 2.18 | 1.807 / 44.3 | element 3 |
| 6 | 12.193 | 10.789 | air |  |
| 7 | 47.013 | 2.433 | 1.833 / 41.8 | element 4 |
| 8 | -138.976 | 3.39 | air |  |
| 9 | -23.286 | 9.7 | 1.837 / 51.9 | element 5 |
| 10 | -21.573 | 0.135 | air |  |
| 11 | 51.904 | 3.324 | 1.848 / 23.4 | element 6 |
| 12 | 26.009 | 2.682 | air |  |
| 13 | 85.346 | 1 | 1.848 / 23.4 | element 7 |
| 14 | 31.429 | 4 | 1.776 / 50.6 | element 8 |
| 15 | -43.746 | 40.90726 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.7 | mm | 0.1 | printed | Table III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the picture size 24 x 36 mm.
- Radius r6 is printed as 2.193 in the description. Used: 12.193, as in the claim.
- The image distance is printed as 39.9 mm. From the table it is 40.91 mm, so 40.9 was probably
  meant. The calculated value is used.
- The table is for an object at infinity. For an object at 178 mm the space after surface 4 is 0.25
  mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
