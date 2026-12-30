# Zoom lens, 11 elements, 1 to 12.02 mm, f/1.85 to 2.58

- lens: US5583697A/embodiment-1
- source: US5583697A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.02
- f_number: 1.85 to 2.58
- half_field_deg: 30.5 to 2.81
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear-focus type zoom lens with movable second
and fourth lens units for zooming and focusing". It has 11 elements and 1 aspheric surface. The
focal length is 1 to 12.02 mm at f/1.85 to 2.58, with a half field of 30.5 to 2.81 degrees. The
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.5 | 0.18 | 4.04 | 1.8 | 0.4078228 |
| 2 | 3.43 | not given | not given | 2.56 | 1.66 | 0.77 | 1.434999 |
| 3 | 12.02 | 2.58 | 2.81 | 3.97 | 0.26 | 1.54 | 0.64846 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.3897 | 0.2554 | 1.84666 / 23.8 | element 1 |
| 2 | 4.9463 | 1.1395 | 1.60311 / 60.7 | element 2 |
| 3 | -41.5252 | 0.0393 | air |  |
| 4 | 4.0366 | 0.5697 | 1.6968 / 55.5 | element 3 |
| 5 | 9.6212 | d5 | air |  |
| 6 | 6.6736 | 0.1179 | 1.883 / 40.8 | element 4 |
| 7 | 1.2243 | 0.5206 | air |  |
| 8 | -2.1809 | 0.1179 | 1.713 / 53.8 | element 5 |
| 9 | 2.1809 | 0.1965 | air |  |
| 10 | 2.7665 | 0.334 | 1.84666 / 23.8 | element 6 |
| 11 | -19.2755 | d11 | air |  |
| 12 | infinity | 0.22 | air | stop |
| 13 | 3.4259 | 0.5697 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -7.2054 | 0.0295 | air |  |
| 15 | 2.2478 | 0.5501 | 1.63854 / 55.4 | element 8 |
| 16 | -18.232 | 0.1091 | air |  |
| 17 | 5.8076 | 0.1375 | 1.80518 / 25.4 | element 9 |
| 18 | 1.5742 | d18 | air |  |
| 19 | 1.7973 | 0.1375 | 1.84666 / 23.8 | element 10 |
| 20 | 1.4 | 0.0393 | air |  |
| 21 | 1.638 | 0.5108 | 1.51633 / 64.2 | element 11 |
| 22 | -7.518 | 0.5894 | air |  |
| 23 | infinity | 0.9823 | 1.51633 / 64.2 | plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 1.6807 | -2.0709E-02 | -1.6438E-03 | -5.0373E-04 | 2.223E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 3.43 | mm | 0.0137 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 12.02 | mm | 0.0481 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a wide-angle focal length of 1.
- The text calls the conic constant A.
- The film stays in place; the image distance behind the glass block changes in the table by as much
  as d18 does, because the block is given at a fixed distance behind the last lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
