# Zoom lens, 9 elements, 35.998 to 101.987 mm, f/2.63 to 5.83

- lens: US5182673A/embodiment-23
- source: US5182673A
- example: Embodiment 23 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.998 to 101.987
- f_number: 2.63 to 5.83
- half_field_deg: 32.05 to 11.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 9 elements and 2 aspheric surfaces. The focal length is 35.998 to 101.987 mm at f/2.63 to
5.83, with a half field of 32.05 to 11.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d17 |
|---|---|---|---|---|---|
| 1 | 35.998 | 2.63 | 32.05 | 26.796 | 7.065382 |
| 2 | 60.6 | not given | not given | 10.485 | 16.78205 |
| 3 | 101.987 | 5.83 | 11.75 | 0.8 | 33.12713 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -75.61 | 1 | 1.835 / 42.98 | element 1 |
| 2 | 36.909 | 1.755 | air |  |
| 3 | 40.442 | 4.041 | 1.84666 / 23.83 | element 2 |
| 4 | 183.707 | d4 | air |  |
| 5 | 20.506 | 7.045 | 1.56138 / 45.23 | element 3 |
| 6 | -250.205 | 0.8 | air |  |
| 7 | 24.543 | 3.773 | 1.5168 / 64.2 | element 4, asphere |
| 8 | -116.994 | 0.551 | air |  |
| 9 | -58.118 | 1 | 1.8503 / 32.18 | element 5 |
| 10 | 18.648 | 8.695 | 1.497 / 81.61 | element 6 |
| 11 | -33.248 | 1 | air |  |
| 12 | infinity | 12.713 | air | stop |
| 13 | -56.396 | 6.86 | 1.7847 / 26.06 | element 7 |
| 14 | -11.814 | 1 | 1.883 / 40.8 | element 8 |
| 15 | -51.477 | 4.97 | air |  |
| 16 | -12.778 | 1 | 1.62041 / 60.34 | element 9, asphere |
| 17 | -39.766 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.806579 | -1.11456E-05 | -5.08768E-08 | -1.06122E-10 | 1.80469E-13 |
| 16 | -0.551248 | -7.16839E-06 | 7.92465E-09 | -3.13423E-10 | 4.44033E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.998 | mm | 0.144 | printed | Embodiment 23 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | Embodiment 23 in text.md |
| f_3 | focal length | position 3 | 101.987 | mm | 0.408 | printed | Embodiment 23 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Embodiment 37 of the patent has the same lens elements; only the stop or the rear group moves a
  little differently.
- The table was read by an AI from the text of the patent and traced before it was taken.
