# Zoom lens, 7 elements, 29 to 78 mm, f/4.8 to 9.8

- lens: US6072638A/embodiment-1
- source: US6072638A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 78
- f_number: 4.8 to 9.8
- half_field_deg: 37.6 to 15.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 7
elements and 2 aspheric surfaces. The focal length is 29 to 78 mm at f/4.8 to 9.8, with a half field
of 37.6 to 15.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 29 | 4.8 | 37.6 | 11.69 | 8.3 |
| 2 | 50 | 6.5 | 23.7 | 5.42 | 29.41 |
| 3 | 78 | 9.8 | 15.6 | 2.3 | 57.55 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.161 | 2 | 1.83481 / 42.7 | element 1 |
| 2 | 10.268 | 3.64 | 1.71983 / 29.1 | element 2 |
| 3 | -49.423 | 1.07 | air |  |
| 4 | 16.634 | 3.98 | 1.48749 / 70.2 | element 3 |
| 5 | -11.93 | 1.5 | 1.845 / 24 | element 4 |
| 6 | -91.891 | 1.54 | air |  |
| 7 | 51.75 | 2.83 | 1.73077 / 40.5 | element 5 |
| 8 | -16.95 | 0.75 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -63.533 | 2.69 | 1.58547 / 29.9 | element 6, asphere |
| 11 | -28.012 | 5.12 | air |  |
| 12 | -10.003 | 1.4 | 1.6968 / 55.5 | element 7 |
| 13 | -106.461 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 5.761E-05 | -7.034E-08 | 1.382E-09 |
| 10 | 0 | 6.248E-05 | -3.904E-08 | 6.182E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.3 | mm | 0.174 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 29.41 | mm | 0.3 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 57.55 | mm | 0.468 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Behind the stop the surface numbers of the patent are one lower.
- The table was read by an AI from the text of the patent and traced before it was taken.
