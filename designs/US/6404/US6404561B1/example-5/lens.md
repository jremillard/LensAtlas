# Zoom lens, 16 elements, 7.53 to 50.62 mm, f/2.49 to 3.6

- lens: US6404561B1/example-5
- source: US6404561B1
- example: Example 5 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.53 to 50.62
- f_number: 2.49 to 3.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens apparatus". It has 16 elements and 2
aspheric surfaces. The focal length is 7.53 to 50.62 mm at f/2.49 to 3.6. The table gives 3
positions.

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

| position | focal length | F-number | d5 | d12 | d22 | d26 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 7.53 | 2.49 | 1 | 28.057 | 1 | 1.98 | 2.026702 |
| 2 | 25.47 | 3.05 | 30.382 | 4.668 | 6.964 | 1.521 | 2.040698 |
| 3 | 50.62 | 3.6 | 47.888 | 1 | 4.489 | 8.16 | 2.05701 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.849 | 1.2 | 1.78578 / 23 | element 1 |
| 2 | 49.954 | 3.953 | 1.4931 / 83.58 | element 2 |
| 3 | 270.579 | 0.1 | air |  |
| 4 | 58.704 | 2.8 | 1.4931 / 83.58 | element 3 |
| 5 | 162.001 | d5 | air |  |
| 6 | 35.027 | 0.8 | 1.7545 / 51.57 | element 4 |
| 7 | 9.368 | 7.57 | air |  |
| 8 | -36.274 | 0.8 | 1.7545 / 51.57 | element 5 |
| 9 | 62.467 | 3.501 | 1.84831 / 29.79 | element 6 |
| 10 | -17.8 | 0.52 | air |  |
| 11 | -15.004 | 0.8 | 1.71236 / 53.1 | element 7 |
| 12 | -98.611 | d12 | air | asphere |
| 13 | infinity | 0.8 | air | stop |
| 14 | 12.908 | 1.79 | 1.85 / 40.04 | element 8 |
| 15 | 62.919 | 4.104 | air |  |
| 16 | 13.503 | 2.925 | 1.64205 / 56.4 | element 9 |
| 17 | -14.608 | 0.8 | 1.84666 / 23.82 | element 10 |
| 18 | 9.386 | 0.275 | air |  |
| 19 | 7.311 | 1.352 | 1.48853 / 70.29 | element 11 |
| 20 | 14.663 | 1.488 | air | asphere |
| 21 | 35.435 | 1.462 | 1.7985 / 22.6 | element 12 |
| 22 | -37.996 | d22 | air |  |
| 23 | 25.595 | 0.8 | 1.81916 / 42.89 | element 13 |
| 24 | 10.073 | 2.866 | air |  |
| 25 | 11.166 | 1.263 | 1.7985 / 22.6 | element 14 |
| 26 | 13.792 | d26 | air |  |
| 27 | 33.413 | 1.371 | 1.84666 / 23.82 | element 15 |
| 28 | 145.103 | 1.102 | air |  |
| 29 | infinity | 3 | 1.5168 / 64.2 | element 16 |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -4.7667E-05 | -8.3476E-08 | -1.9331E-09 |
| 20 | 0 | 5.264E-04 | 3.9582E-06 | 7.4569E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.53 | mm | 0.0301 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 25.47 | mm | 0.102 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 50.62 | mm | 0.202 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
