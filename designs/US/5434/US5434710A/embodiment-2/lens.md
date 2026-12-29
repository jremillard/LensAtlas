# Zoom lens, 8 elements, 28.82 to 82.8 mm, f/4.5 to 5.8

- lens: US5434710A/embodiment-2
- source: US5434710A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.82 to 82.8
- f_number: 4.5 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system comprising three lens
units". It has 8 elements and one aspheric surface. The focal length is 28.82 to 82.8 mm at f/4.5 to
5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d17 |
|---|---|---|---|---|---|---|
| 1 | 28.82 | 4.5 | not given | 42.55 | 7.94 | 38.897299 |
| 2 | 48.8 | 5.1 | not given | 16.81 | 5.95 | 54.746363 |
| 3 | 82.8 | 5.8 | not given | 2 | 3.94 | 80.787506 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.933 | 2.07 | 1.72916 / 54.68 | element 1 |
| 2 | 27.525 | 8.01 | air |  |
| 3 | 130.919 | 1.55 | 1.734 / 51.49 | element 2 |
| 4 | 32.243 | 4.51 | air |  |
| 5 | 29.514 | 4.1 | 1.78472 / 25.71 | element 3 |
| 6 | 45.717 | d6 | air |  |
| 7 | 21.308 | 3.89 | 1.5725 / 57.76 | element 4 |
| 8 | -1115.393 | 0.1 | air |  |
| 9 | 35.685 | 2.54 | 1.63854 / 55.38 | element 5 |
| 10 | 76.983 | 1.33 | air |  |
| 11 | -59.182 | 1.2 | 1.78472 / 25.71 | element 6 |
| 12 | 63.5 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 46.437 | 4.14 | 1.65844 / 50.86 | element 7, asphere |
| 15 | -28.665 | 2.65 | air |  |
| 16 | -235.059 | 2.47 | 1.757 / 47.87 | element 8 |
| 17 | 30.192 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -3.6206E-05 | -3.4581E-08 | -1.0641E-10 | 1.0068E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.82 | mm | 0.115 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.89 | mm | 0.156 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 48.8 | mm | 0.195 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.73 | mm | 0.219 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 82.8 | mm | 0.331 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 80.76 | mm | 0.323 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
