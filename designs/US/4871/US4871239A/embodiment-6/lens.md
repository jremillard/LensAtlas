# Zoom lens, 12 elements, 28.8 to 82.5 mm, f/3.6 to 4.65

- lens: US4871239A/embodiment-6
- source: US4871239A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82.5
- f_number: 3.6 to 4.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system for minimal lens
system length and minimal aberrations". It has 12 elements and 2 aspheric surfaces. The focal length
is 28.8 to 82.5 mm at f/3.6 to 4.65. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d13 | d19 | d23 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.6 | 0.89 | 12.21 | 7.2 | 39.35229 |
| 2 | 50 | 4.1 | 11.164 | 6.165 | 5.4 | 50.80083 |
| 3 | 82.5 | 4.65 | 21.484 | 2 | 4.4 | 59.37305 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.045 | 1.7 | 1.84666 / 23.83 | element 1 |
| 2 | 56.361 | 6.2 | 1.6583 / 58.52 | element 2 |
| 3 | 500 | 0.1 | air |  |
| 4 | 39.173 | 6 | 1.6583 / 58.52 | element 3 |
| 5 | 115.778 | d5 | air |  |
| 6 | 89.321 | 1.3 | 1.807 / 39.71 | element 4, asphere |
| 7 | 14.253 | 6.35 | air |  |
| 8 | -60.952 | 1 | 1.78831 / 47.32 | element 5 |
| 9 | 30.172 | 0.467 | air |  |
| 10 | 23.472 | 5 | 1.78472 / 25.75 | element 6 |
| 11 | -36.296 | 1.94 | air |  |
| 12 | -22.046 | 1 | 1.713 / 53.93 | element 7 |
| 13 | -535.92 | d13 | air |  |
| 14 | 26.368 | 2.983 | 1.72 / 50.31 | element 8 |
| 15 | -102.09 | 0.221 | air |  |
| 16 | 20.663 | 4.7 | 1.56883 / 56.04 | element 9 |
| 17 | -23.553 | 0.2 | air |  |
| 18 | -21.846 | 1.97 | 1.80741 / 31.59 | element 10 |
| 19 | 22.563 | d19 | air |  |
| 20 | 35.905 | 6 | 1.66998 / 39.23 | element 11 |
| 21 | -19.499 | 1.646 | air |  |
| 22 | -22.61 | 1.287 | 1.84666 / 23.83 | element 12, asphere |
| 23 | -87.958 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 4.3342E-06 | 0 | 0 | 0 | 0 |
| 22 | 0 | -2.9567E-05 | -1.0459E-07 | -3.0056E-10 | 3.4265E-12 | -1.9968E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first value of d5 is printed as 0.690; the printed sum of all distances shows that 0.890 is
  meant, as in the other embodiments.
- The index of surface 18 is printed as 1.60741 with the Abbe number 31.59. 1.80741 is meant, the
  glass that the other embodiments print with this Abbe number; with it the focal lengths follow.
- The image distance is not printed.
- The stop is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
