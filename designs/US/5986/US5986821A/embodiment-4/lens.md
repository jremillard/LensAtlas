# Zoom lens, 7 elements, 28 to 70 mm, f/4.3 to 10.75

- lens: US5986821A/embodiment-4
- source: US5986821A
- example: Fourth embodiment, TABLE 7 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 28 to 70
- f_number: 4.3 to 10.75
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries Ltd. from the patent "Two lens group zoom lens system
with a high zooming ratio". It has 7 elements and 1 aspheric surface. The focal length is 28 to 70
mm at f/4.3 to 10.75, with a half field of 36 degrees. The table gives 2 positions.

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
| 1 | 28 | 4.3 | 36 | 9.6388 | 8.1479 |
| 2 | 70 | 10.75 | not given | 2.1909 | 47.4168 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.48069 | 1.45 | 1.71714 / 28.74 | element 1 |
| 2 | 17.59279 | 1.0651 | air |  |
| 3 | -15.9342 | 2.6327 | 1.835 / 42.98 | element 2 |
| 4 | 8.18269 | 0.0721 | air |  |
| 5 | 8.34719 | 3.2 | 1.497 / 81.61 | element 3 |
| 6 | -13.71535 | 1.9 | air |  |
| 7 | 24.48134 | 3.2 | 1.56707 / 59.45 | element 4 |
| 8 | -13.04924 | 0.8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -51.17139 | 2.75 | 1.71778 / 33.86 | element 5 |
| 11 | -13.89045 | 1.4899 | air | asphere |
| 12 | -12.86978 | 0.8 | 1.85 / 42.14 | element 6 |
| 13 | -31.05753 | 1.9636 | air |  |
| 14 | -12.13531 | 0.8 | 1.835 / 42.98 | element 7 |
| 15 | -86.92491 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.19797604 | -3.180115265419E-05 | 4.918745693776E-07 | -5.888868149705E-09 | 3.780920882816E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28 | mm | 0.112 | printed | Fourth embodiment, TABLE 7 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.1479 | mm | 0.168 | printed | Fourth embodiment, TABLE 7 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | Fourth embodiment, TABLE 7 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 47.4168 | mm | 0.42 | printed | Fourth embodiment, TABLE 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the shortest focal length as 8.0 mm. Used here: 28.0 mm, which the table gives.
- The table was read by an AI from the text of the patent and traced before it was taken.
