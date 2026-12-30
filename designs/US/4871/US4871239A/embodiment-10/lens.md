# Zoom lens, 12 elements, 28.8 to 82.5 mm, f/3.6 to 4.65

- lens: US4871239A/embodiment-10
- source: US4871239A
- example: Embodiment 10 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82.5
- f_number: 3.6 to 4.65
- half_field_deg: 36.87 to 14.67
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system for minimal lens
system length and minimal aberrations". It has 12 elements and 2 aspheric surfaces. The focal length
is 28.8 to 82.5 mm at f/3.6 to 4.65, with a half field of 36.87 to 14.67 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.6 | 36.87 | 0.89 | 11.198 | 7.2 | 39.3977 |
| 2 | 50 | 4.1 | 23.365 | 11.14 | 5.158 | 5.4 | 50.84102 |
| 3 | 82.5 | 4.65 | 14.67 | 21.431 | 1 | 4.4 | 59.40124 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.298 | 1.7 | 1.84666 / 23.63 | element 1 |
| 2 | 55.528 | 6.2 | 1.6583 / 58.52 | element 2 |
| 3 | 500 | 0.1 | air |  |
| 4 | 38.317 | 6 | 1.6583 / 58.52 | element 3 |
| 5 | 106.024 | d5 | air |  |
| 6 | 76.935 | 1.3 | 1.807 / 39.71 | element 4, asphere |
| 7 | 13.898 | 6.35 | air |  |
| 8 | -57.915 | 1 | 1.78831 / 47.32 | element 5 |
| 9 | 30.358 | 0.467 | air |  |
| 10 | 23.447 | 5 | 1.78472 / 25.75 | element 6 |
| 11 | -36.021 | 1.94 | air |  |
| 12 | -21.986 | 1 | 1.713 / 53.93 | element 7 |
| 13 | -484.87 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 26.234 | 2.983 | 1.72 / 50.31 | element 8 |
| 16 | -106.279 | 0.221 | air |  |
| 17 | 20.726 | 4.7 | 1.56883 / 56.04 | element 9 |
| 18 | -23.355 | 0.2 | air |  |
| 19 | -21.71 | 1.97 | 1.80741 / 31.59 | element 10 |
| 20 | 22.781 | d20 | air |  |
| 21 | 36.2 | 6 | 1.66998 / 39.23 | element 11 |
| 22 | -19.46 | 1.646 | air |  |
| 23 | -22.391 | 1.287 | 1.84666 / 23.83 | element 12, asphere |
| 24 | -83.384 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 4.6188E-06 | 0 | 0 | 0 | 0 |
| 23 | 0 | -2.9601E-05 | -1.0564E-07 | -3.051E-10 | 3.4132E-12 | -1.9976E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the third element is printed as 165830.; 1.65830 is meant.
- The list of the aspheric terms names surface 22, the table marks surface 23. Surface 23 is right,
  as in the other embodiments: with it the rays meet within 0.3 mm along the axis, with surface 22
  they do not meet.
- The image distance is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
