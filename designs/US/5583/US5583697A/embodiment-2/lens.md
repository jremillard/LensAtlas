# Zoom lens, 11 elements, 1 to 12.08 mm, f/1.85 to 2.53

- lens: US5583697A/embodiment-2
- source: US5583697A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.08
- f_number: 1.85 to 2.53
- half_field_deg: 31.25 to 2.875
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear-focus type zoom lens with movable second
and fourth lens units for zooming and focusing". It has 11 elements and 1 aspheric surface. The
focal length is 1 to 12.08 mm at f/1.85 to 2.53, with a half field of 31.25 to 2.875 degrees. The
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
| 1 | 1 | 1.85 | 31.25 | 0.18 | 4.17 | 1.6 | 0.5046135 |
| 2 | 3.46 | not given | not given | 2.64 | 1.71 | 0.63 | 1.47691 |
| 3 | 12.08 | 2.53 | 2.875 | 4.08 | 0.26 | 1.22 | 0.9048778 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.6519 | 0.263 | 1.84666 / 23.8 | element 1 |
| 2 | 5.1379 | 1.1732 | 1.60311 / 60.7 | element 2 |
| 3 | -37.5887 | 0.0405 | air |  |
| 4 | 4.2987 | 0.5866 | 1.6968 / 55.5 | element 3 |
| 5 | 10.4626 | d5 | air |  |
| 6 | 6.6585 | 0.1214 | 1.883 / 40.8 | element 4 |
| 7 | 1.2109 | 0.536 | air |  |
| 8 | -2.3065 | 0.1214 | 1.713 / 53.8 | element 5 |
| 9 | 2.3065 | 0.2023 | air |  |
| 10 | 2.7604 | 0.3439 | 1.84666 / 23.8 | element 6 |
| 11 | -36.5613 | d11 | air |  |
| 12 | infinity | 0.22 | air | stop |
| 13 | 3.8882 | 0.6068 | 1.6968 / 55.5 | element 7 |
| 14 | -5.6727 | 0.0303 | air |  |
| 15 | 1.9474 | 0.5562 | 1.60311 / 60.7 | element 8 |
| 16 | 11.1719 | 0.3918 | air |  |
| 17 | -5.133 | 0.1416 | 1.84666 / 23.8 | element 9 |
| 18 | 2.326 | d18 | air |  |
| 19 | 3.4236 | 0.5866 | 1.58313 / 59.4 | element 10, asphere |
| 20 | -2.0328 | 0.1214 | 1.84666 / 23.8 | element 11 |
| 21 | -2.4824 | 0.6068 | air |  |
| 22 | infinity | 1.0113 | 1.51633 / 64.2 | plate |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 0.1933 | -3.4852E-02 | -1.5989E-02 | 3.2545E-02 | -2.6019E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 3.46 | mm | 0.0138 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 12.08 | mm | 0.0483 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a wide-angle focal length of 1.
- The text calls the conic constant A.
- The film stays in place; the image distance behind the glass block changes in the table by as much
  as d18 does, because the block is given at a fixed distance behind the last lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
