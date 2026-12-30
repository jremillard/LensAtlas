# Zoom lens, 9 elements, 38.8037 to 121.8076 mm, f/4.1 to 9.1

- lens: US6031669A/numerical-example-4
- source: US6031669A
- example: TABLES 16 to 20 (Numerical Example 4) in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.8037 to 121.8076
- f_number: 4.1 to 9.1
- half_field_deg: 29.35 to 9.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 9 elements and 1 aspheric
surface. The focal length is 38.8037 to 121.8076 mm at f/4.1 to 9.1, with a half field of 29.35 to
9.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d9 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.8037 | 4.1 | 29.35 | 2.1349 | 4.2006 | 2.7064 | 17.6295 | 9.7948 |
| 2 | 75.3455 | 6.5 | 15.45 | 11.6864 | 3.1533 | 3.7537 | 7.5562 | 33.8711 |
| 3 | 121.8076 | 9.1 | 9.8 | 17.5309 | 1.8837 | 5.0233 | 2.5116 | 59.6989 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.8288 | 4.27 | 1.5186 / 69.98 | element 1 |
| 2 | -36.3508 | 1.256 | 1.86074 / 23.01 | element 2 |
| 3 | -59.4438 | d3 | air |  |
| 4 | -20.7606 | 1.13 | 1.77279 / 49.45 | element 3 |
| 5 | 20.1086 | 0.879 | air |  |
| 6 | 20.4284 | 2.888 | 1.86074 / 23.01 | element 4 |
| 7 | 78.7337 | d7 | air |  |
| 8 | 72.6198 | 2.135 | 1.5168 / 64.1 | element 5 |
| 9 | -25.7586 | d9 | air |  |
| 10 | infinity | 2.261 | air | stop |
| 11 | 48.1014 | 3.767 | 1.56384 / 60.69 | element 6 |
| 12 | -11.4959 | 1.13 | 1.80458 / 25.5 | element 7 |
| 13 | -23.2492 | d13 | air |  |
| 14 | -90.8781 | 3.391 | 1.80458 / 25.5 | element 8, asphere |
| 15 | -30.1177 | 4.395 | air |  |
| 16 | -13.9004 | 1.381 | 1.7481 / 52.3 | element 9 |
| 17 | 256.2249 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | 1.8526E-05 | 9.159E-08 | -4.52080E-10 | 4.8462E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.8037 | mm | 0.155 | printed | TABLES 16 to 20 (Numerical Example 4) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.7948 | mm | 0.2328222 | printed | TABLES 16 to 20 (Numerical Example 4) in text.md |
| f_2 | focal length | position 2 | 75.3455 | mm | 0.301 | printed | TABLES 16 to 20 (Numerical Example 4) in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 33.8711 | mm | 0.452073 | printed | TABLES 16 to 20 (Numerical Example 4) in text.md |
| f_3 | focal length | position 3 | 121.8076 | mm | 0.487 | printed | TABLES 16 to 20 (Numerical Example 4) in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 59.6989 | mm | 0.7308456 | printed | TABLES 16 to 20 (Numerical Example 4) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of surface 4 is printed as 1.77728. Used here: 1.77279, the glass with the Abbe number
  49.45 of examples 1 to 3. With it all focal lengths come out within 0.002 % and the second group
  has its printed focal length of -23.2326.
- The patent numbers the surfaces 312 to 327; here they run from 1 to 17.
- For a near object at the magnification -1/30 the last lens group moves forward by 1.278, 1.1225,
  1.0542 mm at the three positions; the object is then 1110.75, 2164.62, 3512.7 mm away.
- The table was read by an AI from the text of the patent and traced before it was taken.
