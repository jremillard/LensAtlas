# Zoom lens, 11 elements, 1 to 11.98 mm, f/1.85 to 2.61

- lens: US5583697A/embodiment-4
- source: US5583697A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 11.98
- f_number: 1.85 to 2.61
- half_field_deg: 30.515 to 2.815
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear-focus type zoom lens with movable second
and fourth lens units for zooming and focusing". It has 11 elements and 1 aspheric surface. The
focal length is 1 to 11.98 mm at f/1.85 to 2.61, with a half field of 30.515 to 2.815 degrees. The
table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.515 | 0.18 | 4.05 | 1.5 | 0.5366749 |
| 2 | 3.49 | not given | not given | 2.57 | 1.66 | 0.55 | 1.487273 |
| 3 | 11.98 | 2.61 | 2.815 | 3.97 | 0.26 | 1.41 | 0.6239605 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.0374 | 0.2554 | 1.84666 / 23.8 | element 1 |
| 2 | 4.7492 | 1.0806 | 1.60311 / 60.7 | element 2 |
| 3 | -91.1602 | 0.0393 | air |  |
| 4 | 4.1983 | 0.5992 | 1.713 / 53.8 | element 3 |
| 5 | 11.4013 | d5 | air |  |
| 6 | 7.3787 | 0.1179 | 1.83481 / 42.7 | element 4 |
| 7 | 1.1897 | 0.5206 | air |  |
| 8 | -2.2785 | 0.1179 | 1.7725 / 49.6 | element 5 |
| 9 | 2.2785 | 0.1681 | air |  |
| 10 | 2.7355 | 0.3536 | 1.84666 / 23.8 | element 6 |
| 11 | -10.9582 | d11 | air |  |
| 12 | infinity | 0.22 | air | stop |
| 13 | 4.7866 | 0.533 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -6.1386 | 0.0295 | air |  |
| 15 | 2.1946 | 0.6133 | 1.63854 / 55.4 | element 8 |
| 16 | -8.7737 | 0.0977 | air |  |
| 17 | 10.0688 | 0.1375 | 1.80518 / 25.4 | element 9 |
| 18 | 1.7171 | d18 | air |  |
| 19 | 1.9982 | 0.1179 | 1.8061 / 41 | element 10 |
| 20 | 1.1685 | 0.7419 | 1.51633 / 64.2 | element 11 |
| 21 | -5.074 | 0.5894 | air |  |
| 22 | infinity | 0.9823 | 1.51633 / 64.2 | plate |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 6.154 | -2.2087E-02 | -4.4972E-03 | 7.248E-04 | -3.4252E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 3.49 | mm | 0.014 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 11.98 | mm | 0.0479 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a wide-angle focal length of 1.
- The text calls the conic constant A.
- The film stays in place; the image distance behind the glass block changes in the table by as much
  as d18 does, because the block is given at a fixed distance behind the last lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
