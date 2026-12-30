# Zoom lens, 13 elements, 51.5 to 242.5 mm, f/5

- lens: US4789226A/embodiment-2
- source: US4789226A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.5 to 242.5
- f_number: 5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 13 elements with
spherical surfaces only. The focal length is 51.5 to 242.5 mm at f/5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: behind surface 17, at the distance s17 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d12 | d17 | d23 | s17 |
|---|---|---|---|---|---|---|---|
| 1 | 51.5 | 5 | 1.18 | 36.211 | 15.241 | 38.97517 | 13.241 |
| 2 | 100 | 5 | 16.827 | 20.564 | 8.867 | 60.44685 | 6.867 |
| 3 | 242.5 | 5 | 37.025 | 0.366 | 4.523 | 83.09749 | 2.523 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.395 | 2.5 | 1.84666 / 23.88 | element 1 |
| 2 | 68.149 | 7.5 | 1.48749 / 70.15 | element 2 |
| 3 | -478.561 | 0.1 | air |  |
| 4 | 61.404 | 6 | 1.51742 / 52.41 | element 3 |
| 5 | 1197.293 | d5 | air |  |
| 6 | -2114.022 | 1.5 | 1.7725 / 49.66 | element 4 |
| 7 | 35.576 | 5.4 | air |  |
| 8 | -51.14 | 1.5 | 1.7725 / 49.66 | element 5 |
| 9 | 59.878 | 2.04 | air |  |
| 10 | 60.66 | 5.5 | 1.78472 / 25.71 | element 6 |
| 11 | -57.198 | 1.5 | 1.7724 / 49.66 | element 7 |
| 12 | -713.043 | d12 | air |  |
| 13 | 147.275 | 3.8 | 1.64328 / 47.85 | element 8 |
| 14 | -85.306 | 0.1 | air |  |
| 15 | 37.347 | 7.4 | 1.48749 / 70.15 | element 9 |
| 16 | -62.692 | 1.5 | 1.72825 / 28.46 | element 10 |
| 17 | 89.56 | d17 | air |  |
| 18 | 32.932 | 5.27 | 1.48749 / 70.15 | element 11 |
| 19 | 95.696 | 26.39 | air |  |
| 20 | 60.343 | 6.97 | 1.54072 / 47.2 | element 12 |
| 21 | -126.559 | 3.62 | air |  |
| 22 | -24.279 | 1.5 | 1.804 / 46.57 | element 13 |
| 23 | -72.053 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 0.206 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 242.5 | mm | 0.97 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the stop 2.00 mm in front of surface 18 in all embodiments; s17 is d17 less 2.00.
- The image distance is not printed; it is calculated. With it the lens is 181.70 mm long at the
  short end; the printed overall length is 181.71 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
