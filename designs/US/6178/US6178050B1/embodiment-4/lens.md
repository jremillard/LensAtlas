# Zoom lens, 12 elements, 46.088 to 77.2 mm, f/4 to 6.7

- lens: US6178050B1/embodiment-4
- source: US6178050B1
- example: Table 4 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 46.088 to 77.2
- f_number: 4 to 6.7
- half_field_deg: 36 to 24.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 12
elements and 3 aspheric surfaces. The focal length is 46.088 to 77.2 mm at f/4 to 6.7, with a half
field of 36 to 24.5 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d8 | d14 | d17 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 46.6 | infinity | 4 | 36 | 7.73 | 1.5 | 12.66 | 19.31 |
| 2 | 55 | infinity | 4.7 | 32.2 | 7.73 | 1.5 | 8.54 | 30.08 |
| 3 | 77.2 | infinity | 6.7 | 24.5 | 7.73 | 1.5 | 1.96 | 58.55 |
| 4 | 46.088 | 2356.2 | not given | not given | 7.16 | 2.06 | 12.66 | 19.31 |
| 5 | 54.222 | 2349.5 | not given | not given | 7.16 | 2.07 | 8.54 | 30.08 |
| 6 | 75.552 | 2327.6 | not given | not given | 7.16 | 2.07 | 1.96 | 58.55 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.912 | 2 | 1.6968 / 55.5 | element 1 |
| 2 | 19.343 | 5.85 | air |  |
| 3 | 514.005 | 2.6 | 1.48749 / 70.2 | element 2 |
| 4 | -392.456 | 0.55 | air |  |
| 5 | 44.068 | 3.2 | 1.61969 / 43.8 | element 3 |
| 6 | 114.615 | 8.38 | air |  |
| 7 | 19.562 | 3.2 | 1.67243 / 40.6 | element 4 |
| 8 | 24.649 | d8 | air |  |
| 9 | 28.342 | 3.73 | 1.51639 / 54.2 | element 5 |
| 10 | -33.857 | 1.4 | 1.80518 / 25.4 | element 6 |
| 11 | 581.621 | 1 | air | asphere |
| 12 | -205.444 | 1.2 | 1.8091 / 47.7 | element 7 |
| 13 | 115.612 | 2.68 | 1.64627 / 53.3 | element 8 |
| 14 | -30.243 | d14 | air | asphere |
| 15 | 268.394 | 2 | 1.51633 / 64.1 | element 9 |
| 16 | -366.155 | 1.5 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -112.079 | 4.08 | 1.60342 / 38 | element 10, asphere |
| 19 | -22.623 | 1.07 | air |  |
| 20 | -33.742 | 1.6 | 1.7725 / 49.6 | element 11 |
| 21 | -126.855 | 4.58 | air |  |
| 22 | -19.239 | 2 | 1.7725 / 49.6 | element 12 |
| 23 | -86.568 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 6.907E-07 | -4.748E-08 | -3.909E-10 |
| 14 | 0 | 1.638E-05 | 9.765E-08 | 6.324E-10 |
| 18 | 0 | -5.118E-06 | -8.391E-09 | -7E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46.6 | mm | 0.186 | printed | Table 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 19.31 | mm | 0.15 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | Table 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 30.08 | mm | 0.15 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 77.2 | mm | 0.309 | printed | Table 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 58.55 | mm | 0.15 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A6 of surface 11 is printed as -0.4748E-09. It is taken as -0.4748E-07, as only this change brings
  the rays from the axis together (0.4 mm instead of 4 to 12 mm along the axis).
- Positions 1 to 3 are for an object at infinity, 4 to 6 for a near one: the patent says that object
  and film are 2.45 m apart. The object distances follow from that. The film stays in place.
- The patent does not number the diaphragm; here it is surface 17, so every later number is one
  higher than in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
