# Camera lens, 11 elements, 84.91 mm, f/1.44

- lens: US8498063B2/embodiment-2
- source: US8498063B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 84.91
- f_number: 1.44
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Telephoto lens system". It has 11
elements with spherical surfaces only. The focal length is 84.91 mm at f/1.44.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 14.25.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.047 | 11.039 | 1.618 / 63.4 | element 1 |
| 2 | -1761.28 | 0.1 | air |  |
| 3 | 46.636 | 7.127 | 1.8042 / 46.5 | element 2 |
| 4 | 104.034 | 3.042 | air |  |
| 5 | 525.858 | 4.21 | 1.69895 / 30.1 | element 3 |
| 6 | 28.829 | 1.296 | air |  |
| 7 | 32.277 | 8.907 | 1.497 / 81.6 | element 4 |
| 8 | 332.868 | 3.435 | air |  |
| 9 | -1251.008 | 3.978 | 1.84666 / 23.8 | element 5 |
| 10 | -65.462 | 1.5 | 1.744 / 44.9 | element 6 |
| 11 | 32.268 | 14.584 | air |  |
| 12 | infinity | 6.913 | air | stop |
| 13 | 78.628 | 1.5 | 1.62004 / 36.3 | element 7 |
| 14 | 28.442 | 7.177 | 1.83481 / 42.7 | element 8 |
| 15 | -56.304 | 0.457 | air |  |
| 16 | -45.501 | 1 | 1.62588 / 35.7 | element 9 |
| 17 | 197.169 | 4.322 | air |  |
| 18 | 182.553 | 4.5 | 1.834 / 37.3 | element 10 |
| 19 | -48.829 | 4.17 | air |  |
| 20 | -39.125 | 1.3 | 1.84666 / 23.8 | element 11 |
| 21 | -233.572 | 17.656 | air |  |
| 22 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 23 | infinity | 0.521 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.91 | mm | 0.34 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: focal length.
- Field: the plots of the patent are labelled up to this height.
