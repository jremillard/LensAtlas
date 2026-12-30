# Zoom lens, 12 elements, 28.8 to 82.5 mm, f/3.6 to 4.65

- lens: US4871239A/embodiment-5
- source: US4871239A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82.5
- f_number: 3.6 to 4.65
- half_field_deg: 36.67 to 14.67
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system for minimal lens
system length and minimal aberrations". It has 12 elements and 1 aspheric surface. The focal length
is 28.8 to 82.5 mm at f/3.6 to 4.65, with a half field of 36.67 to 14.67 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.6 | 36.67 | 0.89 | 12.506 | 7 | 37.61816 |
| 2 | 50 | 4.1 | 23.365 | 13.931 | 6.405 | 5.2 | 46.52322 |
| 3 | 82.5 | 4.65 | 14.67 | 26.799 | 2 | 4.2 | 50.93421 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.497 | 1.7 | 1.84666 / 23.83 | element 1 |
| 2 | 54.609 | 7.4 | 1.6583 / 58.52 | element 2 |
| 3 | 971.553 | 0.1 | air |  |
| 4 | 39.743 | 5 | 1.6583 / 58.52 | element 3 |
| 5 | 99.22 | d5 | air |  |
| 6 | 49.459 | 1.3 | 1.78831 / 47.32 | element 4 |
| 7 | 13.055 | 6.4 | air |  |
| 8 | -310.756 | 1 | 1.7725 / 49.77 | element 5 |
| 9 | 24.102 | 0.5 | air |  |
| 10 | 19.251 | 3.5 | 1.84666 / 23.83 | element 6 |
| 11 | -158.796 | 2 | air |  |
| 12 | -35.957 | 1 | 1.6968 / 56.47 | element 7 |
| 13 | 79.17 | d13 | air |  |
| 14 | 22.942 | 3 | 1.6589 / 56.41 | element 8 |
| 15 | -79.106 | 0.221 | air |  |
| 16 | 16.541 | 4.5 | 1.56883 / 56.04 | element 9 |
| 17 | -20.474 | 1.5 | 1.80741 / 31.59 | element 10 |
| 18 | 16.807 | d18 | air |  |
| 19 | 56.285 | 4.5 | 1.66998 / 39.23 | element 11 |
| 20 | -17.198 | 1.748 | air |  |
| 21 | -14.966 | 1.5 | 1.84666 / 23.83 | element 12, asphere |
| 22 | -26.671 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 21 | 0 | -1.0791E-05 | 5.4737E-08 | -1.9619E-09 | 2.1636E-11 | -1.0765E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 18 is printed as 16.607. With 16.807 all three focal lengths follow to 0.02
  percent (28.80, 50.01, 82.52); with 16.607 they are 2.7 percent too long.
- The index of surface 17 is printed as 1.60741 with the Abbe number 31.59. 1.80741 is meant, the
  glass that the other embodiments print with this Abbe number; with it the focal lengths follow.
- The heading prints the shortest focal length as 28.6. The table gives 28.80, the value that the
  other embodiments print, so 28.8 is used here.
- The image distance is not printed.
- The stop is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
