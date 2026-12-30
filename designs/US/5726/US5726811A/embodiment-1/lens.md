# Zoom lens, embodiment 1

- lens: US5726811A/embodiment-1
- source: US5726811A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 35.509 to 82.252
- f_number: 4.09 to 9.48
- half_field_deg: 30.73 to 14.71
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact zoom lens system". It has
7 elements and 1 aspheric surface. The focal length is 35.509 to 82.252 mm at f/4.09 to 9.48, with a
half field of 30.73 to 14.71 degrees. The table gives 2 positions.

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
| 1 | 35.509 | 4.09 | 30.73 | 10.7329 | 8.084 |
| 2 | 82.252 | 9.48 | 14.71 | 2.2 | 51.468 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.852 | 1.99 | 1.48749 / 70.44 | element 1 |
| 2 | 72.013 | 1.22 | air |  |
| 3 | -14.991 | 4.1 | 1.8042 / 46.5 | element 2 |
| 4 | 17.237 | 3.25 | 1.5168 / 64.2 | element 3 |
| 5 | -12.165 | 0.1 | air |  |
| 6 | 26.244 | 2 | 1.5168 / 64.2 | element 4 |
| 7 | -38.524 | 1.25 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -33.019 | 2.21 | 1.81474 / 33.27 | element 5, asphere |
| 10 | -14.262 | 1.68 | air |  |
| 11 | -11.105 | 0.95 | 1.7725 / 49.62 | element 6 |
| 12 | -73.949 | 3.5 | air |  |
| 13 | -11.31 | 0.95 | 1.56384 / 60.83 | element 7 |
| 14 | -19.942 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 5.0198495018 | 5.408777947066E-05 | -1.5544528153E-07 | 1.474644558381E-08 | -1.247160879942E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.509 | mm | 0.142 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.084 | mm | 0.213054 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 82.252 | mm | 0.329 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 51.468 | mm | 0.493512 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
