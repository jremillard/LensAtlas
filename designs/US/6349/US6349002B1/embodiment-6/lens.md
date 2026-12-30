# Zoom lens, 8 elements, 7.2 to 13.7 mm, f/3.48 to 4.91

- lens: US6349002B1/embodiment-6
- source: US6349002B1
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 13.7
- f_number: 3.48 to 4.91
- half_field_deg: 30.505 to 16.745
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system and imaging
apparatus equipped with thereof". It has 8 elements and 1 aspheric surface. The focal length is 7.2
to 13.7 mm at f/3.48 to 4.91, with a half field of 30.505 to 16.745 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d10 | d15 |
|---|---|---|---|---|---|---|
| 1 | 7.2 | 3.48 | 30.505 | 15.91734 | 1.0386 | 4.232 |
| 2 | 10 | 4.22 | 22.475 | 11.49608 | 6.56356 | 3.128 |
| 3 | 13.7 | 4.91 | 16.745 | 6.99084 | 11.26581 | 2.931 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 263.6322 | 1.8 | 1.80518 / 25.4 | element 1 |
| 2 | -68.6182 | 1 | 1.713 / 53.9 | element 2 |
| 3 | 12.4331 | d3 | air |  |
| 4 | infinity | 0.8 | air | stop |
| 5 | 6.0247 | 2.5 | 1.744 / 45 | element 3 |
| 6 | -27.5998 | 2.2 | air |  |
| 7 | -4.488 | 0.9 | 1.80518 / 25.4 | element 4 |
| 8 | 9.0355 | 0.6 | air |  |
| 9 | -47.4915 | 2.4 | 1.79668 / 45.4 | element 5 |
| 10 | -5.8028 | d10 | air | asphere |
| 11 | 35.244 | 1 | 1.80518 / 25.4 | element 6 |
| 12 | 24.6025 | 3.2 | 1.58913 / 61.1 | element 7 |
| 13 | -13.4476 | 0.5 | air |  |
| 14 | infinity | 3.34 | 1.5168 / 64.1 | element 8 |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A8 |
|---|---|---|
| 10 | -0.032 | -7.0794E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2 | mm | 0.0288 | printed | Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.232 | mm | 0.0432 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 10 | mm | 0.04 | printed | Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 3.128 | mm | 0.06 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 13.7 | mm | 0.0548 | printed | Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.931 | mm | 0.0822 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
