# Zoom lens, embodiment 1

- lens: US5751496A/embodiment-1
- source: US5751496A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.99
- f_number: 1.85 to 2.95
- half_field_deg: 30.35 to 3.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 10
elements and 3 aspheric surfaces. The focal length is 1 to 9.99 mm at f/1.85 to 2.95, with a half
field of 30.35 to 3.35 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.35 | 0.17 | 2.46 | 0.67 | 0.17 | 0.4676927 |
| 2 | 3.4 | not given | not given | 1.66 | 0.97 | 0.3 | 0.55 | 0.4642567 |
| 3 | 9.99 | 2.95 | 3.35 | 2.53 | 0.1 | 0.68 | 0.17 | 0.4653305 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.0449 | 0.1707 | 1.92286 / 20.9 | element 1 |
| 2 | 3.3675 | 1.1585 | 1.834 / 37.2 | element 2 |
| 3 | -13.1435 | 0.0366 | air |  |
| 4 | 3.0247 | 0.5293 | 1.834 / 37.2 | element 3 |
| 5 | 7.0452 | d5 | air |  |
| 6 | 5.4044 | 0.122 | 1.883 / 40.8 | element 4 |
| 7 | 0.944 | 0.4902 | air |  |
| 8 | -1.1347 | 0.122 | 1.60311 / 60.7 | element 5 |
| 9 | 1.6113 | 0.3976 | 1.84666 / 23.8 | element 6 |
| 10 | -25.7337 | d10 | air |  |
| 11 | 1.34447 | 0.639 | 1.6691 / 55.4 | element 7, asphere |
| 12 | -14.2968 | 0.1707 | air |  |
| 13 | infinity | 0.2195 | air | stop |
| 14 | 2.1993 | 0.122 | 1.92286 / 20.9 | element 8 |
| 15 | 1.1447 | d15 | air |  |
| 16 | 1.22405 | 0.5341 | 1.58313 / 59.4 | element 9, asphere |
| 17 | -2.71745 | d17 | air | asphere |
| 18 | 3.8477 | 0.122 | 1.84666 / 23.8 | element 10 |
| 19 | 1.3705 | 0.4268 | air |  |
| 20 | infinity | 0.8537 | 1.51633 / 64.2 | glass block |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 11 | -0.776778 | -9.05299E-03 | -2.93558E-03 |
| 16 | -0.542795 | -7.4932E-02 | -4.34855E-02 |
| 17 | -0.504954 | 3.08511E-03 | -2.14105E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 3.4 | mm | 0.0136 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 9.99 | mm | 0.04 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1 at the wide-angle end.
- The table was read by an AI from the text of the patent and traced before it was taken.
