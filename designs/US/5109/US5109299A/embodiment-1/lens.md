# Zoom lens, 7 elements, 39.348 to 77.196 mm, f/4.65 to 6.62

- lens: US5109299A/embodiment-1
- source: US5109299A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.348 to 77.196
- f_number: 4.65 to 6.62
- half_field_deg: 28.801 to 15.655
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for compact cameras, a positive front group and a negative rear group. Two
lenses are plastic, one of them with an aspheric surface. It has seven elements. The focal length is
39.35 to 77.2 mm at f/4.65 to f/6.62.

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

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 39.348 | 4.65 | 28.801 | 14.39 | 7.546 |
| 2 | 55.104 | not given | not given | 7.747 | 23.372 |
| 3 | 77.196 | 6.62 | 15.655 | 3 | 45.559 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.7232 | 2.3325 | 1.713 / 53.84 | element 1 |
| 2 | 86.5597 | 1.5167 | air |  |
| 3 | -22.5439 | 3.1266 | 1.834 / 37.16 | element 2 |
| 4 | 40.608 | 2.917 | air |  |
| 5 | -603.1115 | 2.5863 | 1.58313 / 59.36 | element 3 |
| 6 | -18.4149 | 0.15 | air |  |
| 7 | 33.0165 | 2.5265 | 1.50137 / 56.4 | element 4 |
| 8 | -44.5971 | 0.8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -65.8544 | 2.5259 | 1.5005 / 56.68 | element 5, asphere |
| 11 | -21.6372 | 0.3575 | air |  |
| 12 | -40.4041 | 1.3127 | 1.5005 / 56.68 | element 6 |
| 13 | 176.947 | 6.0356 | air |  |
| 14 | -12.4911 | 1.6 | 1.741 / 52.68 | element 7 |
| 15 | -30.2214 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 1.3944E-05 | 6.9628E-08 | -4.6929E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.348 | mm | 0.157 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.546 | mm | 0.12 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 55.104 | mm | 0.22 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 23.372 | mm | 0.12 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 77.196 | mm | 0.309 | printed | Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 45.559 | mm | 0.12 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aspheric terms B, C, D are those of the powers 4, 6, 8; K = 1 in the patent means a sphere here (K
  = 0).
- The patent prints 2w = 148.69 to 122.398 degrees. These are 180 degrees minus the field, in
  reversed order: 57.60 degrees at the short and 31.31 degrees at the long end, which fits 35 mm
  film.
- The table was read by an AI from the text of the patent and traced before it was taken.
