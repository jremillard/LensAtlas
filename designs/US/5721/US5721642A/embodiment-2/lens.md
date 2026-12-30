# Zoom lens, 14 elements, 19.559 to 34 mm, f/2.88

- lens: US5721642A/embodiment-2
- source: US5721642A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 8
- object: finite
- focal_length_mm: 19.559 to 34
- f_number: 2.88
- half_field_deg: 47.66 to 32.165
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 14 elements and 1 aspheric
surface. The focal length is 19.559 to 34 mm at f/2.88, with a half field of 47.66 to 32.165
degrees. The table gives 8 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image.

| position | focal length | object distance | F-number | half field (deg) | d8 | d11 | d13 | d17 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 20.5 | infinity | 2.88 | 47.66 | 19.81245 | 3.53277 | 1.3 | 9.12737 | 38.52111 |
| 2 | 24 | infinity | 2.88 | 42.065 | 13.19465 | 8.03935 | 3.06781 | 6.88872 | 41.10315 |
| 3 | 28 | infinity | 2.88 | 37.34 | 7.5454 | 10.95058 | 5.05089 | 4.40569 | 44.34112 |
| 4 | 34 | infinity | 2.88 | 32.165 | 1 | 12.18067 | 6.45949 | 2 | 50.65352 |
| 5 | 19.559 | 360.9499 | not given | not given | 22.34554 | 0.99968 | 1.3 | 9.12737 | 38.52111 |
| 6 | 22.881 | 360.9499 | not given | not given | 15.67965 | 5.55435 | 3.06781 | 6.88872 | 41.10316 |
| 7 | 26.612 | 360.9499 | not given | not given | 10.03095 | 8.46503 | 5.05089 | 4.40569 | 44.34113 |
| 8 | 32.064 | 360.9499 | not given | not given | 3.5336 | 9.64707 | 6.45949 | 2 | 50.65354 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.2348 | 2.5 | 1.77279 / 49.5 | element 1, asphere |
| 2 | 18.6087 | 12.6784 | air |  |
| 3 | -85.0463 | 2 | 1.78797 / 47.5 | element 2 |
| 4 | 42.8849 | 3.4377 | air |  |
| 5 | -281.6993 | 2.8294 | 1.75692 / 31.6 | element 3 |
| 6 | -91.5606 | 0.2 | air |  |
| 7 | 37.8425 | 3.5687 | 1.75692 / 31.6 | element 4 |
| 8 | 79.7702 | d8 | air |  |
| 9 | 49.3392 | 1.2 | 1.71736 / 29.5 | element 5 |
| 10 | 25.1981 | 8.9627 | 1.5186 / 70 | element 6 |
| 11 | -57.2394 | d11 | air |  |
| 12 | 38.8324 | 2.9313 | 1.713 / 53.9 | element 7 |
| 13 | 141.4542 | d13 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | -45.2367 | 1.2 | 1.7481 / 52.3 | element 8 |
| 16 | 25.3136 | 3.2146 | 1.80518 / 25.4 | element 9 |
| 17 | 86.3355 | d17 | air |  |
| 18 | 49.6845 | 3.788 | 1.65844 / 50.8 | element 10 |
| 19 | -66.2974 | 1.5 | air |  |
| 20 | 52.9095 | 2 | 1.7847 / 26.1 | element 11 |
| 21 | 26.853 | 1.9865 | air |  |
| 22 | 134.4554 | 2.8736 | 1.79668 / 45.4 | element 12 |
| 23 | -107.7591 | 0.2 | air |  |
| 24 | 540.8718 | 5.9855 | 1.6228 / 57 | element 13 |
| 25 | -19.9107 | 1.7 | 1.86074 / 23 | element 14 |
| 26 | -49.3725 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.9665E-06 | 7.7825E-09 | -1.3483E-11 | 2.1699E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.5 | mm | 0.082 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 28 | mm | 0.112 | printed | Embodiment 2 in text.md |
| f_4 | focal length | position 4 | 34 | mm | 0.136 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The near positions: the patent prints the distance from the object to the image plane. The object
  distance from surface 1 is calculated from it. The traced image then falls on the same plane as at
  infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
