# Tilt lens, 15 elements, 84.99 mm, f/2.88

- lens: US11977323B2/embodiment-2
- source: US11977323B2
- example: Numerical embodiment 2, in text.md
- type: tilt lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 84.99
- f_number: 2.88
- half_field_deg: 14.28
- wavelength_um: 0.5876
- reading: AI

## Description

A tilt lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 15 elements with spherical surfaces only. The focal length is 84.99 mm at
f/2.88, with a half field of 14.28 degrees. It is a camera lens whose plane of focus can be tilted
by moving two lens groups sideways.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 169.88 | 2.47 | 1.90243 / 28.6 | element 1 |
| 2 | -294.655 | 2.42 | air |  |
| 3 | 56.139 | 2.99 | 1.49647 / 81.6 | element 2 |
| 4 | 122.477 | 7.46 | air |  |
| 5 | -67.427 | 1.3 | 1.90608 / 27.8 | element 3 |
| 6 | -204.309 | 3.95 | air |  |
| 7 | infinity | 1.34 | air | stop |
| 8 | 115.786 | 5.36 | 1.4972 / 81.7 | element 4 |
| 9 | -24.791 | 1.49 | 1.94976 / 32.3 | element 5 |
| 10 | -34.807 | 1.5 | air |  |
| 11 | -127.254 | 2 | 1.96543 / 31.3 | element 6 |
| 12 | 55.407 | 3.52 | 1.49664 / 81.5 | element 7 |
| 13 | -230.312 | 3.56 | air |  |
| 14 | -38.003 | 1.3 | 2.00089 / 26.8 | element 8 |
| 15 | -597.461 | 3.44 | air |  |
| 16 | -74.761 | 2 | 1.93485 / 33.3 | element 9 |
| 17 | 141.322 | 2.5 | 1.72936 / 54.7 | element 10 |
| 18 | -268.088 | 1.5 | air |  |
| 19 | -8757.5 | 4.83 | 2.00082 / 25.4 | element 11 |
| 20 | -39.075 | 0.8 | air |  |
| 21 | 45.277 | 5.62 | 1.67644 / 32.3 | element 12 |
| 22 | -118.62 | 14.69 | air |  |
| 23 | -34.62 | 1.5 | 1.83386 / 24.2 | element 13 |
| 24 | 10044.01 | 1.14 | air |  |
| 25 | 140.757 | 7 | 1.49716 / 81.6 | element 14 |
| 26 | -33.013 | 16.43 | air |  |
| 27 | -27.568 | 1.5 | 1.79054 / 47.8 | element 15 |
| 28 | -204.124 | 16.49 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.99 | mm | 0.34 | printed | numerical embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 16.49 | mm | 0.06 | printed | numerical embodiment 2 in text.md |
| fa | focal length of surfaces 11 to 13 |  | -72.16 | mm | 0.29 | printed | table 1 in text.md |
| fb | focal length of surfaces 16 to 18 |  | -89.55 | mm | 0.36 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last row of the table has only the effective diameter, no distance. The last distance is the
  printed back focus, 16.49 mm; the printed total length fits.
- Real rays inside the printed effective diameters meet within 5.4 micrometers in the whole field.
- Tilt: two groups move sideways in opposite directions, group A (surfaces 11 to 13) by up to 3.68
  mm and group B (surfaces 16 to 18) by up to 4.52 mm. That tilts the plane of focus and keeps the
  picture in place. The groups were found by their printed focal lengths, -72.16 and -89.55 mm. The
  table here is the centered state.
- The table was read by an AI from the text of the patent and traced before it was taken.
