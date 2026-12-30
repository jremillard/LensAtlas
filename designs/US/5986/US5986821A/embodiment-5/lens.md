# Zoom lens, 7 elements, 29 to 77.5 mm, f/4.17 to 11.14

- lens: US5986821A/embodiment-5
- source: US5986821A
- example: Fifth embodiment, TABLE 9 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29 to 77.5
- f_number: 4.17 to 11.14
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries Ltd. from the patent "Two lens group zoom lens system
with a high zooming ratio". It has 7 elements and 1 aspheric surface. The focal length is 29 to 77.5
mm at f/4.17 to 11.14, with a half field of 36 degrees. The table gives 2 positions.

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
| 1 | 29 | 4.17 | 36 | 10.9868 | 8.1519 |
| 2 | 77.5 | 11.14 | not given | 2.1856 | 54.4143 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.897 | 1.45 | 1.67369 / 31.34 | element 1 |
| 2 | 19.28079 | 1.1186 | air |  |
| 3 | -16.24711 | 2.75 | 1.835 / 42.98 | element 2 |
| 4 | 8.65286 | 0.0248 | air |  |
| 5 | 8.65286 | 3.2 | 1.497 / 81.61 | element 3 |
| 6 | -14.82913 | 1.9 | air |  |
| 7 | 25.29299 | 3.2 | 1.56772 / 53.91 | element 4 |
| 8 | -13.63071 | 0.8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -57.11338 | 2.75 | 1.78278 / 35.69 | element 5 |
| 11 | -15.84022 | 1.9238 | air | asphere |
| 12 | -11.72657 | 0.8 | 1.85 / 42.14 | element 6 |
| 13 | -25.74903 | 1.3969 | air |  |
| 14 | -14.46646 | 0.8 | 1.835 / 42.98 | element 7 |
| 15 | -156.19748 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.08526521 | -4.176057886565E-05 | 3.222316115856E-07 | -5.990036891049E-09 | 2.499524715945E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Fifth embodiment, TABLE 9 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.1519 | mm | 0.174 | printed | Fifth embodiment, TABLE 9 in text.md |
| f_2 | focal length | position 2 | 77.5 | mm | 0.31 | printed | Fifth embodiment, TABLE 9 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 54.4143 | mm | 0.465 | printed | Fifth embodiment, TABLE 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
