# Zoom projection lens, 14 elements, 38.87 to 46.63 mm, f/2.4 to 3

- lens: US7564632B2/example-1
- source: US7564632B2
- example: Data table 1 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 38.87 to 46.63
- f_number: 2.4 to 3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Asia Optical for a projector. The rows run from the screen side to the
display. It has 14 elements with spherical surfaces only. The focal length is 38.87 to 46.63 mm at
f/2.4 to 3. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | d6 | d10 | d13 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.87 | 3300 | 2.4 | 10.4069 | 25.0924 | 3.58 | 0.1533 | 0.4946898 |
| 2 | 46.63 | 3300 | 3 | 3.8 | 15.3404 | 16.5894 | 3.5056 | 0.4409286 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.33 | 1.4 | 1.72825 / 28.5 | element 1 |
| 2 | 37.99 | 5.26 | air |  |
| 3 | 133.71 | 1.2 | 1.48749 / 70.2 | element 2 |
| 4 | 44.68 | 10.87 | air |  |
| 5 | -46.3 | 9.2 | 1.69679 / 55.5 | element 3 |
| 6 | -76.14 | d6 | air |  |
| 7 | -198.07 | 6.2 | 1.83481 / 42.7 | element 4 |
| 8 | -70.33 | 0.1 | air |  |
| 9 | 84.99 | 4.51 | 1.84666 / 23.8 | element 5 |
| 10 | infinity | d10 | air |  |
| 11 | -221.92 | 0.8 | 1.60342 / 38 | element 6 |
| 12 | 40.53 | 7.86 | 1.72916 / 54.7 | element 7 |
| 13 | -110.83 | d13 | air |  |
| 14 | infinity | 11.58 | air | stop |
| 15 | 32.36 | 4.07 | 1.49699 / 81.5 | element 8 |
| 16 | infinity | 0.1 | air |  |
| 17 | 69.91 | 4.48 | 1.72916 / 54.7 | element 9 |
| 18 | -41.27 | 0.8 | 1.76182 / 26.5 | element 10 |
| 19 | 24.55 | 8.13 | air |  |
| 20 | -23.33 | 0.8 | 1.7552 / 27.5 | element 11 |
| 21 | 54.45 | 7.45 | 1.49699 / 81.5 | element 12 |
| 22 | -30.77 | 9.11 | air |  |
| 23 | infinity | 7.45 | 1.84666 / 23.8 | element 13 |
| 24 | -71.79 | d24 | air |  |
| 25 | 110.32 | 6.02 | 1.84666 / 23.8 | element 14 |
| 26 | -110.32 | 10.6 | air |  |
| 27 | infinity | 25 | 1.5168 / 64.17 | glass block or cover glass |
| 28 | infinity | 3 | air |  |
| 29 | infinity | 3 | 1.48749 / 70.24 | glass block or cover glass |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.87 | mm | 0.18 | printed | Data table 1 in text.md |
| f_2 | focal length | position 2 | 46.63 | mm | 0.187 | printed | Data table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed last space of 0.48 mm fits a screen about 3.3 m away, at both ends. The distance of
  the screen is not printed; 3.3 m is used.
- The glass names BK7 and FSL5 are given here as index and Abbe number.
- Surface 14 is the stop, printed as "S".
- The table was read by an AI from the text of the patent and traced before it was taken.
