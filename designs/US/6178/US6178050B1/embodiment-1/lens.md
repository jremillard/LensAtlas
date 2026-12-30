# Zoom lens, 11 elements, 45.946 to 77.2 mm, f/4 to 6.7

- lens: US6178050B1/embodiment-1
- source: US6178050B1
- example: Table 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 45.946 to 77.2
- f_number: 4 to 6.7
- half_field_deg: 36 to 24.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 11
elements and 3 aspheric surfaces. The focal length is 45.946 to 77.2 mm at f/4 to 6.7, with a half
field of 36 to 24.4 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d8 | d14 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 46.6 | infinity | 4 | 36 | 9.21 | 1.2 | 12.65 | 19.96 |
| 2 | 55 | infinity | 4.7 | 32.1 | 9.21 | 1.2 | 8.56 | 30.8 |
| 3 | 77.2 | infinity | 6.7 | 24.4 | 9.21 | 1.2 | 2.03 | 59.47 |
| 4 | 45.946 | 2360.2 | not given | not given | 8.79 | 1.62 | 12.65 | 19.96 |
| 5 | 54.082 | 2353.5 | not given | not given | 8.79 | 1.62 | 8.56 | 30.8 |
| 6 | 75.397 | 2331.3 | not given | not given | 8.79 | 1.62 | 2.03 | 59.47 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.338 | 2 | 1.70806 / 55.2 | element 1 |
| 2 | 19.136 | 5.48 | air |  |
| 3 | 268.777 | 2.6 | 1.49 / 69.8 | element 2 |
| 4 | -230.525 | 0.42 | air |  |
| 5 | 50.393 | 3.2 | 1.61969 / 43.8 | element 3 |
| 6 | 103.402 | 5.37 | air |  |
| 7 | 19.412 | 3.2 | 1.67243 / 40.6 | element 4 |
| 8 | 25.22 | d8 | air |  |
| 9 | 27.989 | 3.64 | 1.51639 / 54.2 | element 5 |
| 10 | -31.18 | 1.4 | 1.80518 / 25.4 | element 6 |
| 11 | 492.794 | 2.12 | air | asphere |
| 12 | -390.209 | 1.2 | 1.741 / 45.8 | element 7 |
| 13 | 38.197 | 2.88 | 1.7427 / 46.6 | element 8 |
| 14 | -31.694 | d14 | air | asphere |
| 15 | infinity | d15 | air | stop |
| 16 | -98.72 | 3.7 | 1.60025 / 38.4 | element 9, asphere |
| 17 | -25.068 | 0.97 | air |  |
| 18 | -41.182 | 1.6 | 1.7784 / 52 | element 10 |
| 19 | -106.824 | 5 | air |  |
| 20 | -18.604 | 2 | 1.77874 / 47.9 | element 11 |
| 21 | -88.731 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 3.191E-09 | -1.025E-08 | 9.042E-11 |
| 14 | 0 | 1.497E-05 | 5.57E-08 | -1.486E-10 |
| 16 | 0 | -7.854E-07 | 4.876E-09 | -1.834E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46.6 | mm | 0.186 | printed | Table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 19.96 | mm | 0.15 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | Table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 30.8 | mm | 0.15 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 77.2 | mm | 0.309 | printed | Table 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 59.47 | mm | 0.15 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1 to 3 are for an object at infinity, 4 to 6 for a near one: the patent says that object
  and film are 2.45 m apart. The object distances follow from that. The film stays in place.
- The patent does not number the diaphragm; here it is surface 15, so every later number is one
  higher than in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
