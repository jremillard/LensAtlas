# Zoom lens, 12 elements, 39.4 to 101.3 mm, f/4.66 to 6.4

- lens: US4854682A/embodiment-4
- source: US4854682A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.4 to 101.3
- f_number: 4.66 to 6.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact high vari-focal ratio zoom lens
system". It has 12 elements and 2 aspheric surfaces. The focal length is 39.4 to 101.3 mm at f/4.66
to 6.4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d21 | d25 |
|---|---|---|---|---|---|
| 1 | 39.4 | 4.66 | 4 | 18.258 | 10.05956 |
| 2 | 63 | not given | 13.787 | 8.471 | 31.44776 |
| 3 | 101.3 | 6.4 | 21.503 | 0.755 | 67.27468 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 404.641 | 2.7999 | 1.834 / 37.16 | element 1 |
| 2 | 41.5187 | 1.3715 | air |  |
| 3 | 36.166 | 5.0772 | 1.6228 / 57.06 | element 2 |
| 4 | 1366.5271 | 0.3388 | air |  |
| 5 | 62.8709 | 5 | 1.55671 / 58.68 | element 3 |
| 6 | -456.8038 | d6 | air |  |
| 7 | -45.8939 | 1.41 | 1.7725 / 49.66 | element 4 |
| 8 | 80.5297 | 0.75 | air |  |
| 9 | 112.9766 | 2.42 | 1.80518 / 25.43 | element 5 |
| 10 | -45.9472 | 2 | air |  |
| 11 | -38.7877 | 1.94 | 1.58313 / 59.36 | element 6, asphere |
| 12 | 140.5472 | 4.7 | air |  |
| 13 | infinity | 3.61 | air | stop |
| 14 | -28.5955 | 2.87 | 1.6393 / 44.88 | element 7 |
| 15 | -16.4853 | 0.3 | air | asphere |
| 16 | 30.4574 | 3.63 | 1.61484 / 51.17 | element 8 |
| 17 | -30.9649 | 0.511 | air |  |
| 18 | -20.6067 | 1.5 | 1.7552 / 27.51 | element 9 |
| 19 | 45.3818 | 2.6991 | air |  |
| 20 | 97.4791 | 4.4 | 1.60311 / 60.7 | element 10 |
| 21 | -21.3811 | d21 | air |  |
| 22 | -43.7538 | 3.61 | 1.78472 / 25.68 | element 11 |
| 23 | -23.4657 | 1.4222 | air |  |
| 24 | -22.6349 | 1.8 | 1.691 / 54.84 | element 12 |
| 25 | 58.4127 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -2.3787E-05 | -2.3981E-07 | 6.9068E-09 | -9.5557E-11 |
| 15 | 0 | 1.7383E-07 | 5.6311E-08 | -1.7467E-09 | 9.6984E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.4 | mm | 0.158 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 101.3 | mm | 0.405 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 39), `f_2`
  (calculated 61.639). The spaces give the same difference in Embodiments 4 and 5.
- The text prints no index for element 3 (ν = 58.68). It is 1.55671, as in Embodiment 5.
- The table was read by an AI from the text of the patent and traced before it was taken.
