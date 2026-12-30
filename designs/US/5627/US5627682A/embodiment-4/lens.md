# Zoom lens, 14 elements, 9.1 to 70.9 mm, f/2

- lens: US5627682A/embodiment-4
- source: US5627682A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.1 to 70.9
- f_number: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 14 elements and
2 aspheric surfaces. The focal length is 9.1 to 70.9 mm at f/2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d7 | d13 | d17 | d27 |
|---|---|---|---|---|---|---|
| 1 | 9.1 | 2 | 1.5 | 16.7751 | 19.3268 | 11.94069 |
| 2 | 24 | not given | 17.5126 | 2.4695 | 17.6197 | 11.94054 |
| 3 | 70.9 | not given | 26.0196 | 10.4032 | 1.2 | 11.92407 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.0114 | 1.9 | 1.8466 / 23.78 | element 1 |
| 2 | 59.6438 | 6 | 1.497 / 81.61 | element 2 |
| 3 | -1072.3002 | 0.1 | air |  |
| 4 | 53.6706 | 5.2 | 1.497 / 81.61 | element 3 |
| 5 | 1760.6009 | 0.1 | air |  |
| 6 | 32.7539 | 4.4 | 1.497 / 81.61 | element 4 |
| 7 | 81.9914 | d7 | air |  |
| 8 | 81.4003 | 1 | 1.72916 / 54.68 | element 5 |
| 9 | 9.7781 | 4.5519 | air |  |
| 10 | -38.8252 | 1 | 1.72916 / 54.68 | element 6 |
| 11 | 41.1005 | 0.2 | air |  |
| 12 | 18.5 | 2.9 | 1.84666 / 23.78 | element 7 |
| 13 | 232.5433 | d13 | air |  |
| 14 | -113.8503 | 1 | 1.497 / 81.61 | element 8 |
| 15 | 78.5774 | 1.1 | air |  |
| 16 | -37.0605 | 1 | 1.618 / 63.38 | element 9 |
| 17 | -185.2564 | d17 | air |  |
| 18 | infinity | 1 | air | stop |
| 19 | 14.2786 | 4 | 1.618 / 63.38 | element 10 |
| 20 | -28.9138 | 0.9 | 1.71736 / 29.51 | element 11 |
| 21 | 60.0357 | 0.2 | air |  |
| 22 | 14.9076 | 2.4 | 1.618 / 63.38 | element 12, asphere |
| 23 | -100.633 | 4.594 | air |  |
| 24 | 19.3938 | 1.3 | 1.72047 / 34.72 | element 13 |
| 25 | 7.1423 | 5.487 | air | asphere |
| 26 | 12.3482 | 1.8 | 1.6516 / 58.52 | element 14 |
| 27 | 57.8228 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 22 | 0 | -9.5827E-05 | -4.2545E-07 | 7.7114E-11 |
| 25 | 0 | -1.4953E-05 | -1.9812E-06 | -5.4445E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.1 | mm | 0.0364 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 70.9 | mm | 0.284 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the thickness of the last lens is 1.8. The patent text repeats the radius
  there (12.3482). With 1.8 the printed ratios of the group focal lengths to the shortest focal
  length follow to the last digit (5.474, 1.952 and 2.026), and the image stays at one place.
- The table was read by an AI from the text of the patent and traced before it was taken.
