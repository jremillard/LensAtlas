# Zoom lens, 16 elements, 51.3 to 292.8 mm, f/4.5

- lens: US4398808A/embodiment-3
- source: US4398808A
- example: EMBODIMENT 3 in text.md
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
| 1 | 51.3 | 4.5 | 1.91 | 96.77 | 2.7 | 98.15 |
| 2 | 122.4 | 4.5 | 44.41 | 43.8 | 13.17 | 98.15 |
| 3 | 292.8 | 4.5 | 86.91 | 1.54 | 12.93 | 98.15 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 527.1 | 4 | 1.834 / 37.2 | element 1 |
| 2 | 114.444 | 13.21 | 1.497 / 81.6 | element 2 |
| 3 | -294.039 | 0.2 | air |  |
| 4 | 106.635 | 8.52 | 1.56873 / 63.1 | element 3 |
| 5 | -45000 | d5 | air |  |
| 6 | 324.033 | 2.2 | 1.7725 / 49.6 | element 4 |
| 7 | 59.094 | 5.57 | air |  |
| 8 | -153.555 | 2 | 1.6968 / 55.5 | element 5 |
| 9 | 57.763 | 6.05 | 1.80518 / 25.4 | element 6 |
| 10 | -397.846 | 2.21 | air |  |
| 11 | -75.115 | 2 | 1.6968 / 55.5 | element 7 |
| 12 | -1633.633 | d12 | air |  |
| 13 | 100.716 | 3.69 | 1.56873 / 63.1 | element 8 |
| 14 | -152.367 | 0.15 | air |  |
| 15 | 95.402 | 1.7 | 1.80518 / 25.4 | element 9 |
| 16 | 41.641 | 5.95 | 1.48749 / 70.1 | element 10 |
| 17 | -225.502 | 0.15 | air |  |
| 18 | 78.911 | 3.26 | 1.56873 / 63.1 | element 11 |
| 19 | -660.382 | d19 | air |  |
| 20 | infinity | 4.32 | air | stop |
| 21 | -51.571 | 1.5 | 1.60311 / 60.7 | element 12 |
| 22 | 154.008 | 0.2 | air |  |
| 23 | 21.617 | 2.99 | 1.7552 / 27.5 | element 13 |
| 24 | 38.57 | 1.1 | air |  |
| 25 | 90.343 | 1.4 | 1.713 / 53.9 | element 14 |
| 26 | 22.5 | 9.53 | air |  |
| 27 | -625.395 | 1.5 | 1.6727 / 32.1 | element 15 |
| 28 | 38.971 | 4.93 | 1.58913 / 61.1 | element 16 |
| 29 | -35.315 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.3 | mm | 0.205 | printed | EMBODIMENT 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 98.15 | mm | 0.3078 | printed | EMBODIMENT 3 in text.md |
| f_2 | focal length | position 2 | 122.4 | mm | 0.49 | printed | EMBODIMENT 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 98.15 | mm | 0.7344 | printed | EMBODIMENT 3 in text.md |
| f_3 | focal length | position 3 | 292.8 | mm | 1.17 | printed | EMBODIMENT 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 98.15 | mm | 1.7568 | printed | EMBODIMENT 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm lies 4.32 mm in front of surface 20 of the patent. It has a row of its own here, so
  the surface numbers behind it are one higher, and d19 is smaller by 4.32.
- The radius of R5 is printed as -0.45E+05.
- The table was read by an AI from the text of the patent and traced before it was taken.
