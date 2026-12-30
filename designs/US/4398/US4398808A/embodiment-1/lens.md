# Zoom lens, 16 elements, 51.3 to 292.8 mm, f/4.5

- lens: US4398808A/embodiment-1
- source: US4398808A
- example: EMBODIMENT 1 in text.md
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
| 1 | 51.3 | 4.5 | 1.64 | 96.97 | 2.7 | 98.96 |
| 2 | 122.4 | 4.5 | 44.14 | 43.99 | 13.17 | 98.96 |
| 3 | 292.8 | 4.5 | 86.64 | 1.73 | 12.93 | 98.96 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 544.953 | 4 | 1.834 / 37.2 | element 1 |
| 2 | 114.136 | 13.17 | 1.497 / 81.6 | element 2 |
| 3 | -288.85 | 0.2 | air |  |
| 4 | 106.829 | 8.54 | 1.56873 / 63.1 | element 3 |
| 5 | -8731.945 | d5 | air |  |
| 6 | 428.922 | 2.2 | 1.7725 / 49.6 | element 4 |
| 7 | 60.279 | 5.04 | air |  |
| 8 | -213.914 | 2 | 1.713 / 53.9 | element 5 |
| 9 | 51.823 | 6.22 | 1.80518 / 25.4 | element 6 |
| 10 | -778.386 | 2.49 | air |  |
| 11 | -73.697 | 2 | 1.6968 / 55.5 | element 7 |
| 12 | -846.906 | d12 | air |  |
| 13 | 99.436 | 3.72 | 1.56873 / 63.1 | element 8 |
| 14 | -151.646 | 0.15 | air |  |
| 15 | 93.467 | 1.7 | 1.80518 / 25.4 | element 9 |
| 16 | 41.434 | 6.06 | 1.48749 / 70.1 | element 10 |
| 17 | -190.628 | 0.15 | air |  |
| 18 | 77.335 | 3.05 | 1.56873 / 63.1 | element 11 |
| 19 | -8794.965 | d19 | air |  |
| 20 | infinity | 4.29 | air | stop |
| 21 | -50.443 | 1.5 | 1.60311 / 60.7 | element 12 |
| 22 | 153.228 | 0.2 | air |  |
| 23 | 21.649 | 2.99 | 1.7552 / 27.5 | element 13 |
| 24 | 38.504 | 1.01 | air |  |
| 25 | 93.36 | 1.4 | 1.6968 / 55.5 | element 14 |
| 26 | 22.509 | 9.03 | air |  |
| 27 | -492.983 | 1.5 | 1.6727 / 32.1 | element 15 |
| 28 | 38.003 | 4.98 | 1.58913 / 61.1 | element 16 |
| 29 | -34.457 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.3 | mm | 0.205 | printed | EMBODIMENT 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 98.96 | mm | 0.3078 | printed | EMBODIMENT 1 in text.md |
| f_2 | focal length | position 2 | 122.4 | mm | 0.49 | printed | EMBODIMENT 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 98.96 | mm | 0.7344 | printed | EMBODIMENT 1 in text.md |
| f_3 | focal length | position 3 | 292.8 | mm | 1.17 | printed | EMBODIMENT 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 98.96 | mm | 1.7568 | printed | EMBODIMENT 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm lies 4.29 mm in front of surface 20 of the patent. It has a row of its own here, so
  the surface numbers behind it are one higher, and d19 is smaller by 4.29.
- The table was read by an AI from the text of the patent and traced before it was taken.
