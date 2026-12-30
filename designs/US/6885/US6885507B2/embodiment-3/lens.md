# Compact camera zoom lens with switching groups, 25-97 mm, embodiment 3

- lens: US6885507B2/embodiment-3
- source: US6885507B2
- example: Embodiment 3, table 3 in text.md
- type: compact camera zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 24.83 to 97
- f_number: 5.4 to 12.7
- half_field_deg: 42.2 to 12.6
- wavelength_um: 0.5876
- reading: AI

## Description

A compact camera zoom lens by PENTAX Corporation from the patent "Zoom lens system which covers a
wide angle range". It has 7 elements and 3 aspheric surfaces. The focal length is 24.83 to 97 mm at
f/5.4 to 12.7, with a half field of 42.2 to 12.6 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 24.83 | 5.4 | 42.2 | 2.5 | 11.61 | 8.5 |
| 2 | 50 | 8.9 | 24.2 | 2.5 | 4 | 37.23 |
| 3 | 70 | 11.7 | 17.2 | 0.3 | 4.09 | 50.64 |
| 4 | 97 | 12.7 | 12.6 | 0.3 | 2.4 | 77.83 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.416 | 1.2 | 1.883 / 40.8 | element 1 |
| 2 | 17.416 | 4.4 | 1.80518 / 25.4 | element 2 |
| 3 | -77 | d3 | air |  |
| 4 | 16.331 | 4 | 1.48749 / 70.2 | element 3 |
| 5 | -11.05 | 1.2 | 1.80518 / 25.4 | element 4 |
| 6 | -251.725 | 0.1 | air |  |
| 7 | 26.653 | 2.94 | 1.72752 / 40.3 | element 5 |
| 8 | -16.897 | d8 | air | stop, asphere |
| 9 | -207.724 | 2.8 | 1.58547 / 29.9 | element 6, asphere |
| 10 | -19.532 | 3.01 | air | asphere |
| 11 | -9.4 | 1.4 | 1.72916 / 54.7 | element 7 |
| 12 | 173.952 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 1.04E-04 | -1.2E-07 | 0 |
| 9 | 0 | 8.95E-05 | 2.64E-07 | 1.21E-08 |
| 10 | 0 | 0 | 9.9E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.83 | mm | 0.0993 | printed | Embodiment 3, table 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.5 | mm | 0.4 | printed | Embodiment 3, table 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 3, table 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 37.23 | mm | 0.4 | printed | Embodiment 3, table 3 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | Embodiment 3, table 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 50.64 | mm | 0.4 | printed | Embodiment 3, table 3 in text.md |
| f_4 | focal length | position 4 | 97 | mm | 0.388 | printed | Embodiment 3, table 3 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 77.83 | mm | 0.4 | printed | Embodiment 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 12 is printed as -173.952 and was read as 173.952: only then do all focal
  lengths and back distances follow.
- The Abbe number of surface 7 is printed as "0.3"; embodiment 5 has the same glass with 40.3.
- The stop is 0.40 mm behind surface 8.
- Between 50 and 70 mm the first two lens groups move closer together.
- The table was read by an AI from the text of the patent and traced before it was taken.
