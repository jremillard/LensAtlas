# Zoom lens, 13 elements, 38.794 to 153.2222 mm, f/3.9 to 10

- lens: US5831768A/embodiment-5
- source: US5831768A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.794 to 153.2222
- f_number: 3.9 to 10
- half_field_deg: 29.35 to 7.82
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens capable of shifting an image". It has 13
elements and 1 aspheric surface. The focal length is 38.794 to 153.2222 mm at f/3.9 to 10, with a
half field of 29.35 to 7.82 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.794 | 3.9 | 29.35 | 2.1349 | 4.4061 | 3.1288 | 16.8012 | 9.0593 |
| 2 | 75.0134 | 6.23 | 15.52 | 12.551 | 2.4325 | 5.1024 | 8.94 | 30.721 |
| 3 | 153.2222 | 10 | 7.82 | 24.9955 | 1.2558 | 6.2791 | 1.8774 | 70.1322 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.3723 | 4.019 | 1.48749 / 70.41 | element 1 |
| 2 | -41.3728 | 1.381 | 1.86074 / 23.01 | element 2 |
| 3 | -63.506 | d3 | air |  |
| 4 | -40.8258 | 1.13 | 1.79668 / 45.37 | element 3 |
| 5 | 21.8873 | 0.88 | air |  |
| 6 | 18.8014 | 3.14 | 1.78472 / 25.8 | element 4 |
| 7 | -125.2349 | 1.005 | air |  |
| 8 | -20.9542 | 1.13 | 1.79668 / 45.37 | element 5 |
| 9 | -221.6574 | d9 | air |  |
| 10 | 437.8482 | 2.135 | 1.5168 / 64.1 | element 6 |
| 11 | -20.1039 | d11 | air |  |
| 12 | infinity | 2.26 | air | stop |
| 13 | -44.4771 | 1.256 | 1.58518 / 30.24 | element 7, asphere |
| 14 | -62.7167 | 0.377 | air |  |
| 15 | 28.0309 | 3.391 | 1.48749 / 70.41 | element 8 |
| 16 | -14.9351 | 1.256 | 1.86074 / 23.05 | element 9 |
| 17 | -24.7823 | 2.009 | air |  |
| 18 | -24.3656 | 1.633 | 1.49108 / 57.57 | element 10 |
| 19 | -20.8522 | d19 | air |  |
| 20 | -62.9139 | 3.14 | 1.80518 / 25.5 | element 11 |
| 21 | -22.4198 | 0.251 | air |  |
| 22 | -53.4113 | 1.256 | 1.79668 / 45.37 | element 12 |
| 23 | -214.28 | 4.27 | air |  |
| 24 | -15.0687 | 1.507 | 1.77279 / 49.45 | element 13 |
| 25 | -827.983 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -2.1495E-05 | -4.1308E-08 | -1.68E-09 | 1.0232E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.794 | mm | 0.155 | printed | Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.0593 | mm | 0.232764 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 75.0134 | mm | 0.3 | printed | Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 30.721 | mm | 0.4500804 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 153.2222 | mm | 0.613 | printed | Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 70.1322 | mm | 0.9193332 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the index of the lens at surface 10 is printed as 1.51860 and taken as
  1.51680, the glass with the printed Abbe number 64.10. Then all focal lengths and image distances
  follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
