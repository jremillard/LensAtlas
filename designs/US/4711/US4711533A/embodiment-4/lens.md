# Zoom lens, 9 elements, 35.9 to 67.7 mm, f/2.9 to 3.6

- lens: US4711533A/embodiment-4
- source: US4711533A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.9 to 67.7
- f_number: 2.9 to 3.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Standard zoom lens system having a large
aperture ratio". It has 9 elements and 1 aspheric surface. The focal length is 35.9 to 67.7 mm at
f/2.9 to 3.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.526 behind surface 10, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d17 |
|---|---|---|---|---|
| 1 | 35.9 | 2.9 | 43.504 | 45.84109 |
| 2 | 50 | not given | 17.845 | 54.59211 |
| 3 | 67.7 | 3.6 | 0.8 | 65.5467 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.5264 | 1.99 | 1.72916 / 54.68 | element 1 |
| 2 | 28.8696 | 9.632 | air |  |
| 3 | -294.52 | 1.691 | 1.6516 / 58.67 | element 2 |
| 4 | 45.7141 | 4.928 | air |  |
| 5 | 46.5958 | 3.8 | 1.834 / 37.16 | element 3 |
| 6 | 174.9368 | d6 | air |  |
| 7 | 62.4073 | 2 | 1.49216 / 57.5 | element 4, asphere |
| 8 | 141.992 | 0.1 | air |  |
| 9 | 30.7359 | 5.2 | 1.617 / 62.79 | element 5 |
| 10 | -90.4209 | 3.753 | air |  |
| 11 | 44.6883 | 4.121 | 1.7432 / 49.31 | element 6 |
| 12 | -75.2903 | 1.02 | 1.7495 / 35.27 | element 7 |
| 13 | 52.6476 | 1.138 | air |  |
| 14 | 266.1049 | 1 | 1.7847 / 26.22 | element 8 |
| 15 | 22.2006 | 4.5 | air |  |
| 16 | -76.086 | 3.383 | 1.68893 / 31.08 | element 9 |
| 17 | -28.7101 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -9.7815E-06 | -6.6935E-09 | -9.0242E-12 | -2.1336E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9 | mm | 0.144 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 67.7 | mm | 0.271 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
