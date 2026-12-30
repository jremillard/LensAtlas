# Zoom lens, 13 elements, 38.8048 to 146.9313 mm, f/4 to 9.7

- lens: US5831768A/embodiment-3
- source: US5831768A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.8048 to 146.9313
- f_number: 4 to 9.7
- half_field_deg: 29.35 to 8.135
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens capable of shifting an image". It has 13
elements and 1 aspheric surface. The focal length is 38.8048 to 146.9313 mm at f/4 to 9.7, with a
half field of 29.35 to 8.135 degrees. The table gives 3 positions.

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
| 1 | 38.8048 | 4 | 29.35 | 2.1349 | 4.3329 | 2.5741 | 16.5467 | 9.4386 |
| 2 | 75.3492 | 6.36 | 15.46 | 12.7708 | 2.2819 | 4.6251 | 9.0592 | 30.9864 |
| 3 | 146.9313 | 9.7 | 8.135 | 25.6207 | 1.2558 | 5.6512 | 2.5116 | 65.9288 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.1332 | 4.019 | 1.5186 / 69.98 | element 1 |
| 2 | -46.6612 | 1.381 | 1.86074 / 23.01 | element 2 |
| 3 | -76.0467 | d3 | air |  |
| 4 | -42.2187 | 1.13 | 1.79668 / 45.37 | element 3 |
| 5 | 21.9169 | 0.88 | air |  |
| 6 | 18.4144 | 3.14 | 1.78472 / 25.8 | element 4 |
| 7 | -163.2882 | 1.13 | air |  |
| 8 | -19.9737 | 1.13 | 1.79668 / 45.37 | element 5 |
| 9 | -130.7137 | d9 | air |  |
| 10 | -382.1379 | 2.135 | 1.5186 / 69.98 | element 6 |
| 11 | -18.9181 | d11 | air |  |
| 12 | infinity | 2.26 | air | stop |
| 13 | -47.6819 | 1.256 | 1.58518 / 30.24 | element 7, asphere |
| 14 | -62.7907 | 0.628 | air |  |
| 15 | 25.6916 | 3.14 | 1.48749 / 70.41 | element 8 |
| 16 | -15.6352 | 1.256 | 1.86074 / 23.01 | element 9 |
| 17 | -26.6752 | 1.507 | air |  |
| 18 | -24.217 | 1.507 | 1.49108 / 57.57 | element 10 |
| 19 | -20.6574 | d19 | air |  |
| 20 | -50.111 | 3.265 | 1.80518 / 25.35 | element 11 |
| 21 | -19.9206 | 0.251 | air |  |
| 22 | -37.0495 | 1.256 | 1.84042 / 43.35 | element 12 |
| 23 | -76.7513 | 3.893 | air |  |
| 24 | -14.3845 | 1.507 | 1.77279 / 49.45 | element 13 |
| 25 | -460.6413 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -2.0952E-05 | -2.2066E-07 | 3.5334E-09 | -5.2491E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.8048 | mm | 0.155 | printed | Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.4386 | mm | 1.3 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 75.3492 | mm | 0.301 | printed | Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 30.9864 | mm | 1.3 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 146.9313 | mm | 1.8 | printed | Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 65.9288 | mm | 1.3 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected: d9 in position 2 is printed as 2.6219 and taken as 2.2819, because d9 and d11
  add up to 6.907 in the other positions; C4 (A4) of surface 13 is printed as -2.0952 x 10^5 and
  read as x 10^-5.
- In position 3 the table gives 148.5 mm instead of the printed 146.93 mm, and the image at 67.15 mm
  instead of 65.93 mm; a small misprint must remain.
- Embodiment 6 is the same lens; three of its numbers differ in print (r3 -75.0467, r6 18.1444, r19
  -20.8522), and its focal lengths follow only with the numbers printed here.
- The table was read by an AI from the text of the patent and traced before it was taken.
