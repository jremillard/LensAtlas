# Zoom lens, 10 elements, 46.144 to 77.2 mm, f/4 to 6.7

- lens: US6178050B1/embodiment-3
- source: US6178050B1
- example: Table 3 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 46.144 to 77.2
- f_number: 4 to 6.7
- half_field_deg: 35.9 to 24.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 10
elements and 2 aspheric surfaces. The focal length is 46.144 to 77.2 mm at f/4 to 6.7, with a half
field of 35.9 to 24.3 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d6 | d13 | d14 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 46.6 | infinity | 4 | 35.9 | 5.54 | 1.2 | 13.04 | 19.54 |
| 2 | 55 | infinity | 4.7 | 32 | 5.54 | 1.2 | 8.8 | 30.47 |
| 3 | 77.2 | infinity | 6.7 | 24.3 | 5.54 | 1.2 | 2.04 | 59.35 |
| 4 | 46.144 | 2359.5 | not given | not given | 5.04 | 1.7 | 13.04 | 19.54 |
| 5 | 54.312 | 2352.9 | not given | not given | 5.04 | 1.7 | 8.8 | 30.47 |
| 6 | 75.639 | 2330.8 | not given | not given | 5.03 | 1.71 | 2.04 | 59.35 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.825 | 2 | 1.6784 / 56.1 | element 1 |
| 2 | 19.283 | 6.62 | air |  |
| 3 | 196.788 | 2.6 | 1.49 / 69.7 | element 2 |
| 4 | -196.815 | 1.97 | air |  |
| 5 | 52.878 | 2.83 | 1.6777 / 50.5 | element 3 |
| 6 | 97.227 | d6 | air |  |
| 7 | 19.676 | 3.2 | 1.65378 / 40.5 | element 4 |
| 8 | 25.469 | 10.65 | air | asphere |
| 9 | 32.288 | 3.41 | 1.51633 / 64.1 | element 5 |
| 10 | -33.824 | 1.4 | 1.80518 / 25.4 | element 6 |
| 11 | 406.932 | 1.25 | air |  |
| 12 | -230.79 | 2.2 | 1.73077 / 40.5 | element 7 |
| 13 | -30.094 | d13 | air | asphere |
| 14 | infinity | d14 | air | stop |
| 15 | -97.941 | 3.7 | 1.6 / 38.4 | element 8 |
| 16 | -24.633 | 1.08 | air |  |
| 17 | -39.228 | 1.6 | 1.78 / 51.9 | element 9 |
| 18 | -99.335 | 4.65 | air |  |
| 19 | -18.837 | 2 | 1.7725 / 49.6 | element 10 |
| 20 | -90.523 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 1.163E-07 | 2.208E-09 | 0 |
| 13 | 0 | 1.502E-05 | 3.162E-08 | 3.123E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46.6 | mm | 0.186 | printed | Table 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 19.54 | mm | 0.15 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | Table 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 30.47 | mm | 0.15 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 77.2 | mm | 0.309 | printed | Table 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 59.35 | mm | 0.15 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 17 is printed as 99.335. It is taken as -99.335: only so do the three focal lengths and the
  back focal distances follow.
- Radius 16 is printed as "-39.Z28". It is read as -39.228.
- Positions 1 to 3 are for an object at infinity, 4 to 6 for a near one: the patent says that object
  and film are 2.45 m apart. The object distances follow from that. The film stays in place.
- The patent does not number the diaphragm; here it is surface 14, so every later number is one
  higher than in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
