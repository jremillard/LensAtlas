# Zoom lens, 8 elements, 35.01 to 104.88 mm

- lens: US4756609A/embodiment-3
- source: US4756609A
- example: Embodiment 3 (claim 8) in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 35.01 to 104.88
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Four component compact zoom lens". It has 8
elements and 1 aspheric surface. The focal length is 35.01 to 104.88 mm. The table gives 4
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d2 | d7 | d10 | d15 |
|---|---|---|---|---|---|
| 1 | 35.01 | 8.701 | 3.759 | 6.187 | 8.79 |
| 2 | 50.48 | 8.04 | 2.433 | 2.786 | 22.61 |
| 3 | 72.79 | 4.99 | 1.226 | 1.204 | 39.69 |
| 4 | 104.88 | 0.8 | 0.612 | 0.5 | 60.38 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.9346 | 2.5 | 1.58913 / 61.3 | element 1 |
| 2 | -170.955 | d2 | air |  |
| 3 | 32.51599 | 1.5 | 1.59044 / 30.9 | element 2, asphere |
| 4 | 32.516 | 0.2 | air |  |
| 5 | 26.4507 | 4.4 | 1.54072 / 47.2 | element 3 |
| 6 | -32.516 | 3.5 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 45.5291 | 1.5 | 1.84666 / 23.8 | element 4 |
| 9 | 14.1057 | 5.234 | 1.49783 / 67 | element 5 |
| 10 | -18.66 | d10 | air |  |
| 11 | -49.1546 | 5.33 | 1.84666 / 23.8 | element 6 |
| 12 | -10.7888 | 1.8 | 1.70181 / 41 | element 7 |
| 13 | -220.343 | 3.54 | air |  |
| 14 | -14.5565 | 2 | 1.65016 / 39.2 | element 8 |
| 15 | 201.766 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 7.050887 | -6.111104E-05 | -2.224872E-07 | 7.54184E-10 | -1.842949E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.01 | mm | 0.14 | printed | Embodiment 3 (claim 8) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.79 | mm | 0.6 | printed | Embodiment 3 (claim 8) in text.md |
| f_2 | focal length | position 2 | 50.48 | mm | 0.202 | printed | Embodiment 3 (claim 8) in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 22.61 | mm | 0.6 | printed | Embodiment 3 (claim 8) in text.md |
| f_3 | focal length | position 3 | 72.79 | mm | 0.291 | printed | Embodiment 3 (claim 8) in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 39.69 | mm | 0.6 | printed | Embodiment 3 (claim 8) in text.md |
| f_4 | focal length | position 4 | 104.88 | mm | 0.42 | printed | Embodiment 3 (claim 8) in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 60.38 | mm | 0.6 | printed | Embodiment 3 (claim 8) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The vertex radius of the aspheric surface 3 is one divided by the printed curvature C.
- The table stands in claim 8; the aspheric terms stand in the description.
- The F-number is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
