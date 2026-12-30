# Zoom lens, 8 elements, 38.7916 to 110.5176 mm, f/4.3 to 8

- lens: US6031669A/numerical-example-2
- source: US6031669A
- example: TABLES 6 to 10 (Numerical Example 2) in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.7916 to 110.5176
- f_number: 4.3 to 8
- half_field_deg: 29.6 to 10.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 8 elements and 2 aspheric
surfaces. The focal length is 38.7916 to 110.5176 mm at f/4.3 to 8, with a half field of 29.6 to
10.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 38.7916 | 4.3 | 29.6 | 2.1349 | 5.2744 | 15.6977 | 12.9903 |
| 2 | 69.6425 | 6.4 | 16.9 | 8.7907 | 3.3907 | 7.5349 | 34.6862 |
| 3 | 110.5176 | 8 | 10.8 | 16.3256 | 1.507 | 1.8837 | 56.0412 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.591 | 3.893 | 1.5186 / 69.98 | element 1 |
| 2 | -62.5551 | 1.381 | 1.86074 / 23.01 | element 2 |
| 3 | -162.4925 | d3 | air |  |
| 4 | -28.7757 | 1.256 | 1.7481 / 52.3 | element 3 |
| 5 | 14.0174 | 0.879 | air |  |
| 6 | 16.0209 | 1.884 | 1.86074 / 23.01 | element 4 |
| 7 | 49.6705 | d7 | air |  |
| 8 | infinity | 2.512 | air | stop |
| 9 | 27.8714 | 4.019 | 1.5186 / 69.98 | element 5, asphere |
| 10 | -7.9972 | 1.507 | 1.86074 / 23.01 | element 6 |
| 11 | -11.8807 | d11 | air |  |
| 12 | -78.0978 | 2.888 | 1.80518 / 25.35 | element 7, asphere |
| 13 | -26.5921 | 3.712 | air |  |
| 14 | -14.1721 | 1.507 | 1.77279 / 49.45 | element 8 |
| 15 | 165.6024 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -4.8655E-05 | -2.0207E-08 | 4.015E-09 | 7.463E-11 |
| 12 | 0 | 1.9859E-05 | 3.9188E-08 | -1.5654E-10 | 3.2889E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.7916 | mm | 0.155 | printed | TABLES 6 to 10 (Numerical Example 2) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 12.9903 | mm | 0.2327496 | printed | TABLES 6 to 10 (Numerical Example 2) in text.md |
| f_2 | focal length | position 2 | 69.6425 | mm | 0.279 | printed | TABLES 6 to 10 (Numerical Example 2) in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 34.6862 | mm | 0.417855 | printed | TABLES 6 to 10 (Numerical Example 2) in text.md |
| f_3 | focal length | position 3 | 110.5176 | mm | 0.442 | printed | TABLES 6 to 10 (Numerical Example 2) in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 56.0412 | mm | 0.6631056 | printed | TABLES 6 to 10 (Numerical Example 2) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The glass of element 6 (surface 10) is printed as 1.80518 / 25.35. With 1.86074 / 23.01, the other
  flint glass of the table, all focal lengths and image distances come out within 0.002 %; with the
  printed glass they are 13 to 17 % too short.
- The focal length of the first lens group is printed as 57.7160, the table gives 57.761 (two digits
  swapped).
- The patent numbers the surfaces 112 to 125; here they run from 1 to 15.
- For a near object at the magnification -1/30 the last lens group moves forward by 1.34, 0.6178,
  0.4827 mm at the three positions; the object is then 1129.74, 2071.07, 3297.08 mm away.
- The table was read by an AI from the text of the patent and traced before it was taken.
