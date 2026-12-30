# Zoom lens, 10 elements, 2.29 to 4.59 mm, f/1.45 to 1.76

- lens: US6809882B2/embodiment-3
- source: US6809882B2
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.29 to 4.59
- f_number: 1.45 to 1.76
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle zoom lens". It has 10
elements with spherical surfaces only. The focal length is 2.29 to 4.59 mm at f/1.45 to 1.76. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d8 | d9 | d19 | d21 |
|---|---|---|---|---|---|---|
| 1 | 2.29 | 1.45 | 15.01 | 4.89 | 3.49 | -0.002625325 |
| 2 | 3.44 | 1.56 | 5.93 | 3.26 | 5.12 | -0.00229703 |
| 3 | 4.59 | 1.76 | 2.21 | 1.63 | 6.76 | -0.01617866 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.89 | 1.05 | 1.7725 / 49.6 | element 1 |
| 2 | 7.17 | 3.19 | air |  |
| 3 | 36.93 | 1.97 | 1.7725 / 49.6 | element 2 |
| 4 | 8.45 | 2.23 | air |  |
| 5 | -9.6 | 0.93 | 1.71736 / 29.5 | element 3 |
| 6 | 13.64 | 0.47 | air |  |
| 7 | 16.7 | 2.54 | 1.84665 / 23.8 | element 4 |
| 8 | -14.69 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 18.56 | 1.84 | 1.80439 / 39.6 | element 5 |
| 11 | -60.26 | 1.97 | air |  |
| 12 | 8.55 | 2.76 | 1.62041 / 60.3 | element 6 |
| 13 | -48.53 | 0.39 | air |  |
| 14 | -17.74 | 2.98 | 1.84665 / 23.8 | element 7 |
| 15 | 7.27 | 0.39 | air |  |
| 16 | 13.93 | 1.8 | 1.62041 / 60.3 | element 8 |
| 17 | -17.8 | 0.18 | air |  |
| 18 | 20.52 | 1.93 | 1.69679 / 55.5 | element 9 |
| 19 | -17.92 | d19 | air |  |
| 20 | infinity | 3.32 | 1.5168 / 64.2 | element 10 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.29 | mm | 0.00916 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 3.44 | mm | 0.0138 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 4.59 | mm | 0.0184 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the heads of the zoom positions as "W T M"; the middle column belongs to the
  middle position.
- The table was read by an AI from the text of the patent and traced before it was taken.
