# Lens with several focus positions, 9 elements, 121.01 to 121.99 mm, f/2.8

- lens: US6552857B2/embodiment-10
- source: US6552857B2
- example: Embodiment 10 in text.md
- type: lens with several focus positions
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 121.01 to 121.99
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A lens with several focus positions by PENTAX Corporation from the patent "Soft-focus lens system".
It has 9 elements with spherical surfaces only. The focal length is 121.01 to 121.99 mm at f/2.8.
The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 2.37 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d14 | d16 | d18 |
|---|---|---|---|---|---|
| 1 | 121.99 | 2.8 | 16.7 | 3.49 | 59 |
| 2 | 121.01 | 2.8 | 1.13 | 6.07 | 71.99 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.976 | 4.93 | 1.72916 / 54.7 | element 1 |
| 2 | 132.426 | 0.1 | air |  |
| 3 | 48.289 | 4.58 | 1.5924 / 68.3 | element 2 |
| 4 | 72.725 | 5.18 | air |  |
| 5 | 115.905 | 2 | 1.60342 / 38 | element 3 |
| 6 | 41.161 | 18.52 | air |  |
| 7 | 42.313 | 5.02 | 1.5924 / 68.3 | element 4 |
| 8 | 205.089 | 5.53 | air |  |
| 9 | -75.554 | 1.5 | 1.57501 / 41.5 | element 5 |
| 10 | 45.706 | 3.43 | air |  |
| 11 | 242.531 | 1.5 | 1.6668 / 33 | element 6 |
| 12 | 60.378 | 0.3 | air |  |
| 13 | 56.943 | 8.56 | 1.804 / 46.6 | element 7 |
| 14 | -68.338 | d14 | air |  |
| 15 | -57.071 | 4.44 | 1.80518 / 25.4 | element 8 |
| 16 | -35.823 | d16 | air |  |
| 17 | -32.819 | 1.7 | 1.69895 / 30.1 | element 9 |
| 18 | -74.319 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 121.99 | mm | 0.488 | printed | Embodiment 10 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 59 | mm | 0.73194 | printed | Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 121.01 | mm | 0.484 | printed | Embodiment 10 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 71.99 | mm | 0.72606 | printed | Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- r4 is printed as 75.725 and was read as 72.725: only then do both focal lengths and both back
  focus distances agree, to 0.01 %.
- Position 1 is the normal setting, position 2 the soft-focus setting.
- The table was read by an AI from the text of the patent and traced before it was taken.
