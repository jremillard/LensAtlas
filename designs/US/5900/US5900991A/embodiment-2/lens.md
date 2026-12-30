# Zoom lens, embodiment 2

- lens: US5900991A/embodiment-2
- source: US5900991A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29.074 to 66.862
- f_number: 4.05 to 9.31
- half_field_deg: 35.96 to 17.93
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact wide-angle zoom lens
system". It has 7 elements and 1 aspheric surface. The focal length is 29.074 to 66.862 mm at f/4.05
to 9.31, with a half field of 35.96 to 17.93 degrees. The table gives 2 positions.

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
| 1 | 29.074 | 4.05 | 35.96 | 7.97 | 7.63 |
| 2 | 66.862 | 9.31 | 17.93 | 2.2 | 40.659 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.261 | 2 | 1.8061 / 40.73 | element 1 |
| 2 | -100 | 0.6 | air | asphere |
| 3 | 16.338 | 3.5 | 1.84666 / 23.78 | element 2 |
| 4 | 10.96 | 3.5 | 1.51823 / 58.96 | element 3 |
| 5 | -14.127 | 0.1 | air |  |
| 6 | 36.681 | 1.6 | 1.51742 / 52.15 | element 4 |
| 7 | -24.582 | 1 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -37.453 | 2.03 | 1.76182 / 26.55 | element 5 |
| 10 | -14.382 | 1.62 | air |  |
| 11 | -14.683 | 0.8 | 1.8042 / 46.5 | element 6 |
| 12 | -378.032 | 3.53 | air |  |
| 13 | -10.058 | 1.2 | 1.8042 / 46.5 | element 7 |
| 14 | -23.384 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 200 | 1.249741714561E-04 | 1.401483220193E-06 | -6.210198872018E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.074 | mm | 0.116 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.63 | mm | 0.174444 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 66.862 | mm | 0.267 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 40.659 | mm | 0.401172 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
