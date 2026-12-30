# Zoom lens, embodiment 5

- lens: US5726811A/embodiment-5
- source: US5726811A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 34.138 to 82.389
- f_number: 4.09 to 9.88
- half_field_deg: 31.66 to 14.67
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact zoom lens system". It has
7 elements and 1 aspheric surface. The focal length is 34.138 to 82.389 mm at f/4.09 to 9.88, with a
half field of 31.66 to 14.67 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 34.138 | 4.09 | 31.66 | 9.2094 | 8.487 |
| 2 | 82.389 | 9.88 | 14.67 | 2.2 | 50.413 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.812 | 1.66 | 1.5079 / 62.24 | element 1 |
| 2 | 42.37 | 0.82 | air |  |
| 3 | -14.541 | 4.31 | 1.835 / 42.98 | element 2 |
| 4 | 14.789 | 2.98 | 1.54699 / 52.4 | element 3 |
| 5 | -12.959 | 0.44 | air |  |
| 6 | 23.877 | 2.33 | 1.497 / 81.61 | element 4 |
| 7 | -22.667 | 1.25 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -31.112 | 2.07 | 1.80518 / 25.46 | element 5, asphere |
| 10 | -15.026 | 2.37 | air |  |
| 11 | -10.789 | 0.95 | 1.834 / 37.34 | element 6 |
| 12 | -53.749 | 2.74 | air |  |
| 13 | -12.8 | 1.23 | 1.51943 / 66.75 | element 7 |
| 14 | -29.469 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0.9691606678 | 3.848477089595E-05 | -9.427513205174E-09 | 8.16556914356E-09 | -6.948318355497E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.138 | mm | 0.137 | printed | Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.487 | mm | 0.204828 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 82.389 | mm | 0.33 | printed | Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 50.413 | mm | 0.494334 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the index 1.450790 of the first lens, one digit too many. With 1.50790 the focal
  lengths and image distances of both positions come out as printed, so 1.50790 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
