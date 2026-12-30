# Zoom lens, 7 elements, 29 to 88 mm, f/4.8 to 10.9

- lens: US6072638A/embodiment-6
- source: US6072638A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 88
- f_number: 4.8 to 10.9
- half_field_deg: 36.9 to 13.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 7
elements and 2 aspheric surfaces. The focal length is 29 to 88 mm at f/4.8 to 10.9, with a half
field of 36.9 to 13.9 degrees. The table gives 3 positions.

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
| 1 | 29 | 4.8 | 36.9 | 11.45 | 8.35 |
| 2 | 50 | 6.4 | 23.6 | 5.23 | 29.3 |
| 3 | 88 | 10.9 | 13.9 | 1.52 | 67.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.704 | 2 | 1.83481 / 42.7 | element 1 |
| 2 | 10.351 | 3.68 | 1.70119 / 29.9 | element 2 |
| 3 | -40.917 | 0.81 | air |  |
| 4 | 16.484 | 3.98 | 1.48749 / 70.2 | element 3 |
| 5 | -12.489 | 1.5 | 1.845 / 24.1 | element 4 |
| 6 | -97.314 | 1.25 | air |  |
| 7 | 51.75 | 2.83 | 1.73077 / 40.5 | element 5 |
| 8 | -16.95 | 1.4 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -59.035 | 2.69 | 1.58547 / 29.9 | element 6, asphere |
| 11 | -24.859 | 4.72 | air |  |
| 12 | -10.091 | 1.4 | 1.71757 / 53.3 | element 7 |
| 13 | -136.037 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 5.761E-05 | -7.034E-08 | 1.382E-09 |
| 10 | 0 | 6.345E-05 | -1.911E-07 | 7E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.35 | mm | 0.174 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 29.3 | mm | 0.3 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 88 | mm | 0.352 | printed | Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 67.2 | mm | 0.528 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Behind the stop the surface numbers of the patent are one lower.
- The table was read by an AI from the text of the patent and traced before it was taken.
