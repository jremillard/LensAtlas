# Zoom lens, 16 elements, 51.3 to 292.8 mm, f/4.5

- lens: US4398808A/embodiment-4
- source: US4398808A
- example: EMBODIMENT 4 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.3 to 292.8
- f_number: 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens of high magnification". It
has 16 elements with spherical surfaces only. The focal length is 51.3 to 292.8 mm at f/4.5. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d12 | d19 | d29 |
|---|---|---|---|---|---|---|
| 1 | 51.3 | 4.5 | 1.69 | 96.95 | 2.7 | 98.49 |
| 2 | 122.4 | 4.5 | 44.19 | 43.98 | 13.17 | 98.49 |
| 3 | 292.8 | 4.5 | 86.69 | 1.72 | 12.93 | 98.49 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 554.732 | 4 | 1.834 / 37.2 | element 1 |
| 2 | 113.716 | 13.25 | 1.497 / 81.6 | element 2 |
| 3 | -287.872 | 0.2 | air |  |
| 4 | 106.765 | 8.58 | 1.56873 / 63.1 | element 3 |
| 5 | -6235.324 | d5 | air |  |
| 6 | 527.828 | 2.2 | 1.7725 / 49.6 | element 4 |
| 7 | 60.733 | 4.93 | air |  |
| 8 | -231.597 | 2 | 1.6968 / 55.5 | element 5 |
| 9 | 51.726 | 6.28 | 1.80518 / 25.4 | element 6 |
| 10 | -1012.08 | 2.62 | air |  |
| 11 | -75.605 | 2 | 1.6968 / 55.5 | element 7 |
| 12 | -1546.937 | d12 | air |  |
| 13 | 116.652 | 3.51 | 1.56873 / 63.1 | element 8 |
| 14 | -158.719 | 0.15 | air |  |
| 15 | 85.589 | 1.7 | 1.80518 / 25.4 | element 9 |
| 16 | 42.12 | 6.09 | 1.497 / 81.6 | element 10 |
| 17 | -178.919 | 0.15 | air |  |
| 18 | 78.817 | 3.13 | 1.51633 / 64.1 | element 11 |
| 19 | -1026.131 | d19 | air |  |
| 20 | infinity | 4.19 | air | stop |
| 21 | -54.921 | 1.3 | 1.6968 / 55.5 | element 12 |
| 22 | 209.218 | 0.2 | air |  |
| 23 | 21.9 | 3.14 | 1.7552 / 27.5 | element 13 |
| 24 | 39.727 | 1.15 | air |  |
| 25 | 92.936 | 1.5 | 1.6968 / 55.5 | element 14 |
| 26 | 22.391 | 9.55 | air |  |
| 27 | -872.268 | 1.3 | 1.6727 / 32.1 | element 15 |
| 28 | 38.896 | 4.92 | 1.58913 / 61.1 | element 16 |
| 29 | -35.733 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.3 | mm | 0.205 | printed | EMBODIMENT 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 98.49 | mm | 0.3078 | printed | EMBODIMENT 4 in text.md |
| f_2 | focal length | position 2 | 122.4 | mm | 0.49 | printed | EMBODIMENT 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 98.49 | mm | 0.7344 | printed | EMBODIMENT 4 in text.md |
| f_3 | focal length | position 3 | 292.8 | mm | 1.17 | printed | EMBODIMENT 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 98.49 | mm | 1.7568 | printed | EMBODIMENT 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm lies 4.19 mm in front of surface 20 of the patent. It has a row of its own here, so
  the surface numbers behind it are one higher, and d19 is smaller by 4.19.
- The table was read by an AI from the text of the patent and traced before it was taken.
