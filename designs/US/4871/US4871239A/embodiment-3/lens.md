# Zoom lens, 13 elements, 36 to 102 mm, f/3.6 to 4.65

- lens: US4871239A/embodiment-3
- source: US4871239A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 3.6 to 4.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system for minimal lens
system length and minimal aberrations". It has 13 elements and 1 aspheric surface. The focal length
is 36 to 102 mm at f/3.6 to 4.65. The table gives 3 positions.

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

| position | focal length | F-number | d5 | d13 | d18 | d23 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.6 | 0.9 | 15.505 | 4.673 | 36.76662 |
| 2 | 60 | 4.2 | 9.586 | 8.926 | 2.566 | 45.362 |
| 3 | 102 | 4.65 | 17.809 | 2.36 | 0.909 | 53.43524 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.926 | 2.2 | 1.84666 / 23.83 | element 1 |
| 2 | 44.896 | 7.15 | 1.67 / 57.07 | element 2 |
| 3 | -326.54 | 0.1 | air |  |
| 4 | 29.132 | 3.25 | 1.6968 / 56.47 | element 3 |
| 5 | 50.276 | d5 | air |  |
| 6 | 66.325 | 1.2 | 1.7725 / 49.77 | element 4 |
| 7 | 14.43 | 3.95 | air |  |
| 8 | -1357.755 | 1.15 | 1.67 / 57.07 | element 5 |
| 9 | 34.737 | 0.3 | air |  |
| 10 | 19.885 | 2.68 | 1.84666 / 23.83 | element 6 |
| 11 | 114.785 | 1.62 | air |  |
| 12 | -29.666 | 1.15 | 1.618 / 63.39 | element 7 |
| 13 | 79.294 | d13 | air |  |
| 14 | 24.547 | 3.15 | 1.67 / 57.07 | element 8 |
| 15 | -71.33 | 0.15 | air |  |
| 16 | 36.161 | 6 | 1.5168 / 64.2 | element 9 |
| 17 | -15.061 | 2.5 | 1.80741 / 31.59 | element 10 |
| 18 | 87.398 | d18 | air |  |
| 19 | 59.168 | 3 | 1.72 / 42.02 | element 11 |
| 20 | -22.059 | 3.605 | air |  |
| 21 | -25.806 | 0.035 | 1.5179 / 52.31 | element 12, asphere |
| 22 | -22.822 | 1.8 | 1.805 / 40.97 | element 13 |
| 23 | 503.492 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 21 | 0 | -6.602E-05 | -5.22E-08 | -6.4384E-09 | 1.1612E-10 | -8.4797E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first value of d13 is printed as 5.505; the printed sum of all distances (66.067) shows that
  15.505 is meant. With it the focal length is 36.00, with 5.505 it is 74.6.
- The term A10 of surface 21 is printed as -0.11612 x 10^-9. The minus sign is wrong: with + the
  rays of the full aperture meet within 0.3 mm along the axis at all three positions, with - they
  spread over 1.2 to 7.7 mm; A10 is positive in the other embodiments too.
- The image distance is not printed.
- The stop is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
