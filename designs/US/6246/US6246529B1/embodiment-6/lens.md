# Zoom lens, 10 elements, 20.6 to 34 mm, f/4

- lens: US6246529B1/embodiment-6
- source: US6246529B1
- example: Embodiment 6, table 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 20.6 to 34
- f_number: 4
- half_field_deg: 47.6 to 32.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide-angle zoom lens system". It
has 10 elements and 2 aspheric surfaces. The focal length is 20.6 to 34 mm at f/4, with a half field
of 47.6 to 32.4 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d9 | d19 |
|---|---|---|---|---|---|---|
| 1 | 20.6 | 4 | 47.6 | 16.026 | 8.519 | 37 |
| 2 | 34 | 4 | 32.4 | 2.243 | 1.4 | 53.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.206 | 1.5 | 1.7725 / 49.6 | element 1 |
| 2 | 16.443 | 7.887 | air | asphere |
| 3 | 85.215 | 1.5 | 1.804 / 46.6 | element 2 |
| 4 | 27.101 | 6.662 | air |  |
| 5 | 32.995 | 4.789 | 1.84666 / 23.8 | element 3 |
| 6 | 74.7 | d6 | air |  |
| 7 | 58.537 | 4.475 | 1.51742 / 52.4 | element 4 |
| 8 | -24.656 | 1.5 | 1.804 / 46.6 | element 5 |
| 9 | -72.058 | d9 | air |  |
| 10 | infinity | 1.8 | air | stop |
| 11 | -364.978 | 2.647 | 1.60729 / 49.2 | element 6 |
| 12 | -32.717 | 0.1 | air |  |
| 13 | 26.39 | 4.928 | 1.48749 / 70.2 | element 7 |
| 14 | -26.39 | 1.5 | 1.834 / 37.2 | element 8 |
| 15 | -560.543 | 9.647 | air |  |
| 16 | 41.983 | 1.5 | 1.84666 / 23.8 | element 9 |
| 17 | 21.986 | 3.089 | air |  |
| 18 | -89.046 | 3.3 | 1.58913 / 61.2 | element 10 |
| 19 | -23.799 | d19 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.74 | 5.285E-06 | 8.655E-09 | 6.283E-12 |
| 19 | 0 | 6.784E-06 | 1.28E-08 | -5.151E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | Embodiment 6, table 6, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37 | mm | 0.1236 | printed | Embodiment 6, table 6, in text.md |
| f_2 | focal length | position 2 | 34 | mm | 0.136 | printed | Embodiment 6, table 6, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 53.3 | mm | 0.204 | printed | Embodiment 6, table 6, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
