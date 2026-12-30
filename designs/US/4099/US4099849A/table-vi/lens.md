# Camera lens, 9 elements, 35 mm, f/2

- lens: US4099849A/table-vi
- source: US4099849A
- example: Table VI in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Vivitar Corporation from the patent "Wide angle objective". It has 9 elements with
spherical surfaces only. The focal length is 35 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 10.73 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.195 | 2.998 | 1.517 / 64.2 | element 1 |
| 2 | 20.569 | 7.074 | air |  |
| 3 | -96.642 | 2.829 | 1.785 / 25.7 | element 2 |
| 4 | -58.277 | 0.726 | air |  |
| 5 | 18.356 | 4.321 | 1.723 / 38 | element 3 |
| 6 | 12.649 | 11.925 | air |  |
| 7 | 53.996 | 2.8 | 1.831 / 36.5 | element 4 |
| 8 | -172.838 | 3 | air |  |
| 9 | -22.95 | 2.695 | 1.741 / 27.8 | element 5 |
| 10 | -276.177 | 0.72 | air |  |
| 11 | -76.849 | 6.081 | 1.757 / 47.7 | element 6 |
| 12 | -19.8 | 2 | air |  |
| 13 | 51.599 | 3 | 1.847 / 23.8 | element 7 |
| 14 | 31.353 | 2.332 | air |  |
| 15 | 82.914 | 7 | 1.8 / 42.3 | element 8 |
| 16 | -25.647 | 3 | 1.805 / 25.5 | element 9 |
| 17 | -57.034 | 39.5947 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.1 | printed | Table VI in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the picture size 24 x 36 mm.
- The image distance is printed as 40.5 mm. From the table it is 39.59 mm, so 39.5 was probably
  meant. The calculated value is used.
- In the text the glass of the last lens stands one line too low.
- The table is for an object at infinity. For an object at 230.1 mm the space after surface 12 is
  0.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
