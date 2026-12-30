# Camera lens, 7 elements, 134.891 mm, f/2.06

- lens: US5781340A/embodiment-3
- source: US5781340A
- example: Table 3, Embodiment 3 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 134.891
- f_number: 2.06
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikon Corporation from the patent "Gauss lens with image stabilizing function". It
has 7 elements with spherical surfaces only. The focal length is 134.891 mm at f/2.06.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.232 | 14 | 1.6935 / 53.72 | element 1 |
| 2 | -559.42 | 3 | 1.64831 / 33.75 | element 2 |
| 3 | 391.8626 | 10 | air |  |
| 4 | 47.557 | 8 | 1.72 / 50.17 | element 3 |
| 5 | 86.869 | 3 | air |  |
| 6 | 606.559 | 3 | 1.75692 / 31.62 | element 4 |
| 7 | 33.3406 | 10 | air |  |
| 8 | infinity | 30 | air | stop |
| 9 | -33.889 | 3 | 1.68893 / 31.07 | element 5 |
| 10 | -141.658 | 5 | air |  |
| 11 | -148.666 | 5 | 1.76684 / 46.79 | element 6 |
| 12 | -45.006 | 1 | air |  |
| 13 | 134.712 | 4 | 1.79668 / 45.37 | element 7 |
| 14 | -210.1268 | 6.5102 | air |  |
| 15 | infinity | 2 | 1.5168 / 64.12 | plane plate |
| 16 | infinity | 55.8969 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 134.891 | mm | 0.54 | printed | Table 3, Embodiment 3 in text.md |
| bf | paraxial focus from the last surface |  | 55.8969 | mm | 0.809346 | printed | Table 3, Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the space after surface 3 is printed 8.0001 and taken as 10.0000. With it the
  focal length is 134.891, the focal length of the front group 267.065 and the image distance
  55.897, all as printed. With the printed value they are 132.98, 285.48 and 59.72.
- The patent also prints the indices for the g line.
- The lenses of the rear group (surfaces 11 to 14) can move sideways to steady the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
