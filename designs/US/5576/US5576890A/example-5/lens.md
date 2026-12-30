# Zoom lens, 17 elements, 28.8 to 77.63 mm, f/2.8

- lens: US5576890A/example-5
- source: US5576890A
- example: Numerical Example 5 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 77.63
- f_number: 2.8
- half_field_deg: 36.9 to 15.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 17 elements and 2 aspheric
surfaces. The focal length is 28.8 to 77.63 mm at f/2.8, with a half field of 36.9 to 15.55 degrees.
The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d13 | d19 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 2.8 | 36.9 | 44.57 | 1.29 | 10.32 | 50.80695 |
| 2 | 51.91 | 2.8 | not given | 13.71 | 11.29 | 5.88 | 55.61919 |
| 3 | 77.63 | 2.8 | 15.55 | 1.67 | 21.29 | 1.44 | 60.42137 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.701 | 2.2 | 1.83481 / 42.7 | element 1, asphere |
| 2 | 43.329 | 16 | air |  |
| 3 | -663.644 | 2 | 1.83481 / 42.7 | element 2 |
| 4 | 35.965 | 5 | 1.84666 / 23.8 | element 3 |
| 5 | 96.556 | 1.5 | air |  |
| 6 | 56.255 | 2.5 | 1.84666 / 23.8 | element 4 |
| 7 | 62.609 | d7 | air |  |
| 8 | 78.988 | 1.5 | 1.84666 / 23.8 | element 5, asphere |
| 9 | 39.104 | 7.5 | 1.713 / 53.8 | element 6 |
| 10 | -85.722 | 0.1 | air |  |
| 11 | 41.699 | 7 | 1.7725 / 49.6 | element 7 |
| 12 | -136.277 | 1.5 | 1.84666 / 23.8 | element 8 |
| 13 | 183.298 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 413.138 | 4.1 | 1.84666 / 23.8 | element 9 |
| 16 | -27.684 | 1.1 | 1.7725 / 49.6 | element 10 |
| 17 | 53.17 | 2.8 | air |  |
| 18 | -32.983 | 1.1 | 1.83481 / 42.7 | element 11 |
| 19 | -4847.456 | d19 | air |  |
| 20 | -80.792 | 1.2 | 1.84666 / 23.8 | element 12 |
| 21 | -461.613 | 3.5 | 1.713 / 53.8 | element 13 |
| 22 | -36.396 | 0.1 | air |  |
| 23 | 45.586 | 1.8 | 1.76182 / 26.5 | element 14 |
| 24 | 37.053 | 3.5 | air |  |
| 25 | -159.162 | 2.5 | 1.6968 / 55.5 | element 15 |
| 26 | -56.467 | 0.1 | air |  |
| 27 | 95.167 | 5 | 1.713 / 53.8 | element 16 |
| 28 | -47.606 | 1.4 | 1.84666 / 23.8 | element 17 |
| 29 | -121.554 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 7.15543E-07 | -2.45904E-10 | -1.41751E-13 |
| 8 | 0 | -3.12771E-07 | 9.59892E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Numerical Example 5 in text.md |
| f_2 | focal length | position 2 | 51.91 | mm | 0.208 | printed | Numerical Example 5 in text.md |
| f_3 | focal length | position 3 | 77.63 | mm | 0.311 | printed | Numerical Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A4 of surface 8 is printed as +3.12771 x 10^-7. It is taken with a minus sign: the light from the
  middle of the picture then meets within 0.02 mm of the axis at every position (0.38 mm as
  printed).
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.014 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
