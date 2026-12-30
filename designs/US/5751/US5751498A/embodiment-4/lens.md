# Zoom lens, 7 elements, 29.05 to 83 mm, f/3.6 to 10.3

- lens: US5751498A/embodiment-4
- source: US5751498A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.05 to 83
- f_number: 3.6 to 10.3
- half_field_deg: 30.1 to 11.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 7
elements and 1 aspheric surface. The focal length is 29.05 to 83 mm at f/3.6 to 10.3, with a half
field of 30.1 to 11.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.75 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 29.05 | 3.6 | 30.1 | 9.5 | 7.05 |
| 2 | 50 | 6.2 | 18.9 | 4.76 | 24.8 |
| 3 | 83 | 10.3 | 11.7 | 2.15 | 52.74 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.519 | 2 | 1.58144 / 40.7 | element 1 |
| 2 | 63.956 | 1.26 | air |  |
| 3 | -13.675 | 3.5 | 1.834 / 37.2 | element 2 |
| 4 | -77.662 | 0.5 | air |  |
| 5 | 212.248 | 2.98 | 1.48749 / 70.2 | element 3 |
| 6 | -14.5 | 0.1 | air |  |
| 7 | 31.509 | 3.46 | 1.51823 / 59 | element 4 |
| 8 | -8.315 | 1.4 | 1.83481 / 42.7 | element 5 |
| 9 | -14.134 | d9 | air |  |
| 10 | -31.994 | 2.15 | 1.58547 / 29.9 | element 6, asphere |
| 11 | -20.351 | 3.75 | air |  |
| 12 | -7.667 | 1.5 | 1.6968 / 55.5 | element 7 |
| 13 | -40.281 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 1.4588E-04 | 6.7501E-07 | 3.1082E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.05 | mm | 0.116 | printed | Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.05 | mm | 0.1743 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 24.8 | mm | 0.3 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 83 | mm | 0.332 | printed | Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 52.74 | mm | 0.498 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the shortest focal length is 29.05 mm, the text has 39.05. The printed zoom
  ratio of 2.86 and the back focus belong to 29.05 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
