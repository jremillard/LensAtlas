# Zoom lens, 9 elements, 5.76 to 14.75 mm, f/2.8 to 5.2

- lens: US6268964B1/embodiment-2
- source: US6268964B1
- example: Embodiment 2, tables 3 and 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 5.76 to 14.75
- f_number: 2.8 to 5.2
- half_field_deg: 33.3 to 13.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Step zoom lens". It has 9
elements and 1 aspheric surface. The focal length is 5.76 to 14.75 mm at f/2.8 to 5.2, with a half
field of 33.3 to 13.8 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 5.76 | 2.8 | 33.3 | 12.201 | 10.453 | 3.646 | -0.0002928133 |
| 2 | 6.58 | 3 | 29.6 | 9.247 | 9.603 | 4.496 | -0.0002027514 |
| 3 | 7.39 | 3.1 | 26.6 | 7.135 | 8.753 | 5.346 | -0.0003467047 |
| 4 | 9.03 | 3.4 | 22.1 | 4.519 | 7.052 | 7.047 | -0.0006911485 |
| 5 | 11.48 | 4 | 17.6 | 2.9 | 4.501 | 9.598 | -0.000327847 |
| 6 | 14.75 | 5.2 | 13.8 | 2.9 | 1.1 | 12.999 | -0.001371721 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.093 | 1.2 | 1.6691 / 55.4 | element 1, asphere |
| 2 | 5.738 | 4.381 | air |  |
| 3 | -27.439 | 1.1 | 1.834 / 37.2 | element 2 |
| 4 | 13.687 | 0.748 | air |  |
| 5 | 13.013 | 2.305 | 1.80518 / 25.4 | element 3 |
| 6 | -162.028 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 23.881 | 2.004 | 1.816 / 46.6 | element 4 |
| 9 | -55.291 | 0.1 | air |  |
| 10 | 13.847 | 2.6 | 1.48749 / 70.2 | element 5 |
| 11 | -13.847 | 1 | 1.80518 / 25.4 | element 6 |
| 12 | -53.397 | 4.678 | air |  |
| 13 | 13.711 | 1 | 1.84666 / 23.8 | element 7 |
| 14 | 7.373 | 0.991 | air |  |
| 15 | 30.093 | 2 | 1.61772 / 49.8 | element 8 |
| 16 | -78.471 | 1.182 | air |  |
| 17 | 13.391 | 2 | 1.83481 / 42.7 | element 9 |
| 18 | 21.092 | d18 | air |  |
| 19 | infinity | 5 | 1.51633 / 64.1 | filters as one block |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 9.806E-05 | 6.76E-07 | 1.711E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.76 | mm | 0.023 | printed | Embodiment 2, tables 3 and 4, in text.md |
| f_2 | focal length | position 2 | 6.58 | mm | 0.0263 | printed | Embodiment 2, tables 3 and 4, in text.md |
| f_3 | focal length | position 3 | 7.39 | mm | 0.0296 | printed | Embodiment 2, tables 3 and 4, in text.md |
| f_4 | focal length | position 4 | 9.03 | mm | 0.0361 | printed | Embodiment 2, tables 3 and 4, in text.md |
| f_5 | focal length | position 5 | 11.48 | mm | 0.0459 | printed | Embodiment 2, tables 3 and 4, in text.md |
| f_6 | focal length | position 6 | 14.75 | mm | 0.059 | printed | Embodiment 2, tables 3 and 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
