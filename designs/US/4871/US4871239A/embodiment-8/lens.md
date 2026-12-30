# Zoom lens, 12 elements, 28.8 to 97.5 mm, f/3.6 to 4.65

- lens: US4871239A/embodiment-8
- source: US4871239A
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 97.5
- f_number: 3.6 to 4.65
- half_field_deg: 36.67 to 12.49
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system for minimal lens
system length and minimal aberrations". It has 12 elements and 2 aspheric surfaces. The focal length
is 28.8 to 97.5 mm at f/3.6 to 4.65, with a half field of 36.67 to 12.49 degrees. The table gives 3
positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.6 | 36.67 | 0.89 | 14.318 | 7.2 | 39.55448 |
| 2 | 50 | 4.1 | 23.365 | 10.492 | 7.866 | 5.4 | 51.80765 |
| 3 | 97.5 | 4.65 | 12.49 | 23.859 | 2 | 4.4 | 62.67534 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 222.369 | 1.7 | 1.84666 / 23.83 | element 1 |
| 2 | 74.136 | 6.2 | 1.6583 / 58.52 | element 2 |
| 3 | -368.794 | 0.1 | air |  |
| 4 | 37.209 | 6 | 1.6583 / 58.52 | element 3 |
| 5 | 91.995 | d5 | air |  |
| 6 | 123.272 | 1.3 | 1.807 / 39.71 | element 4, asphere |
| 7 | 14.911 | 6.35 | air |  |
| 8 | -49.23 | 1 | 1.78831 / 47.32 | element 5 |
| 9 | 33.484 | 0.467 | air |  |
| 10 | 26.342 | 5 | 1.78472 / 25.75 | element 6 |
| 11 | -34.442 | 1.94 | air |  |
| 12 | -21.04 | 1 | 1.713 / 53.93 | element 7 |
| 13 | -133.711 | d13 | air |  |
| 14 | 25.672 | 2.983 | 1.72 / 50.31 | element 8 |
| 15 | -90.432 | 0.221 | air |  |
| 16 | 22.201 | 4.7 | 1.56883 / 56.04 | element 9 |
| 17 | -24.258 | 0.2 | air |  |
| 18 | -22.31 | 1.97 | 1.80741 / 31.59 | element 10 |
| 19 | 24.684 | d19 | air |  |
| 20 | 38.141 | 6 | 1.61293 / 36.96 | element 11 |
| 21 | -18.253 | 1.646 | air |  |
| 22 | -20.472 | 1.287 | 1.84666 / 23.83 | element 12, asphere |
| 23 | -74.397 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 4.9419E-06 | 0 | 0 | 0 | 0 |
| 22 | 0 | -2.9735E-05 | -1.1946E-07 | -4.2523E-10 | 2.9324E-12 | -1.8909E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 97.5 | mm | 0.39 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first value of d5 is printed as 0.690; the printed sum of all distances shows that 0.890 is
  meant.
- The radius of surface 20 is printed as 36.141. With 38.141 all three focal lengths follow to 0.01
  percent; with 36.141 they are 4 to 6 percent too short.
- The index of surface 18 is printed as 1.60741 with the Abbe number 31.59. 1.80741 is meant, the
  glass that the other embodiments print with this Abbe number; with it the focal lengths follow.
- The heading prints the shortest focal length as 28.6. The table gives 28.80, the value that the
  other embodiments print, so 28.8 is used here.
- The image distance is not printed.
- The stop is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
