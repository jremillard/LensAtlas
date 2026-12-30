# Anamorphic zoom lens, 9 elements, 10.3 to 26.19 mm, f/2.7

- lens: US5184223A/embodiment-4
- source: US5184223A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, toroid
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 26.19
- f_number: 2.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a video camera by Olympus Optical Co., Ltd. from the patent "Electronic imaging
apparatus". The last four elements have different radii in the two directions, so that the image is
stretched in height by 1.33 times. The focal length is 10.3 to 26.19 mm in width and 13.74 to 34.92
mm in height. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Toroid: the first radius is in the YZ plane, the second in the XZ plane. The patent prints them as
  R and r. Both profiles are circles.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 4.7.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d10 | d24 |
|---|---|---|---|---|---|---|
| 1 | 10.3 | 2.7 | 1 | 0.8 | 12.749 | 1.280482 |
| 2 | 16.409 | 2.7 | 7.459 | 1.8 | 5.29 | 1.281706 |
| 3 | 26.19 | 2.7 | 12.749 | 0.8 | 1 | 1.283699 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 22.9782 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | sphere | 16.5102 | 0.3 | air |  |
| 3 | sphere | 17.8333 | 4.7 | 1.72916 / 54.68 | element 2 |
| 4 | sphere | infinity | d4 | air |  |
| 5 | sphere | 37.6803 | 0.9 | 1.6968 / 56.49 | element 3 |
| 6 | sphere | 8.9763 | 2.58 | air |  |
| 7 | sphere | -13.9148 | 0.8 | 1.617 / 62.79 | element 4 |
| 8 | sphere | 52.3345 | d8 | air |  |
| 9 | sphere | 26.918 | 1.7 | 1.84666 / 23.78 | element 5 |
| 10 | sphere | infinity | d10 | air |  |
| 11 | sphere | infinity | 1.8 | air | stop |
| 12 | toroid | y: 14.1276, x: 29.4596 | 2.1 | 1.80518 / 25.43 | element 6 |
| 13 | toroid | y: -13.1097, x: -14.4996 | 0.33 | air |  |
| 14 | toroid | y: -10.9672, x: -9.1605 | 4.4237 | 1.80518 / 25.43 | element 7 |
| 15 | toroid | y: 11.5472, x: 15.0204 | 0.4 | air |  |
| 16 | toroid | y: 17.0453, x: 17.2834 | 3.85 | 1.58913 / 60.97 | element 8 |
| 17 | toroid | y: -13.7064, x: -10.5496 | 0.2 | air |  |
| 18 | toroid | y: 273.7502, x: 61.6049 | 2.1 | 1.65844 / 50.86 | element 9 |
| 19 | toroid | y: -53.4914, x: -28.4625 | 13.8 | air |  |
| 20 | sphere | infinity | 1.6 | 1.51633 / 64.15 |  |
| 21 | sphere | infinity | 4.4 | 1.54771 / 62.83 |  |
| 22 | sphere | infinity | 0.5 | air |  |
| 23 | sphere | infinity | 0.6 | 1.51633 / 64.15 |  |
| 24 | sphere | infinity | d24 | air |  |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length in the XZ plane | position 1 | 10.3 | mm | 0.0412 | printed | Embodiment 4 in text.md |
| f_3 | focal length in the XZ plane | position 3 | 26.19 | mm | 0.105 | printed | Embodiment 4 in text.md |
| f_y_1 | focal length in the YZ plane | position 1 | 13.74 | mm | 0.05 | printed | Embodiment 4 in text.md |
| f_y_3 | focal length in the YZ plane | position 3 | 34.92 | mm | 0.12 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number 2.7 is for the XZ plane; the patent prints 3.6 for the YZ plane, which is the same pupil.
- The patent does not print the focal lengths of the middle position; the calculated values are
  16.41 mm in x and 21.88 mm in y.
- The printed image height is 4.7.
- The table was read by an AI from the text of the patent and traced before it was taken.
