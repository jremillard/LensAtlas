# Tilt lens, 13 elements, 84.99 mm, f/2.88

- lens: US11977323B2/embodiment-1
- source: US11977323B2
- example: Numerical embodiment 1, in text.md
- type: tilt lens
- elements: 13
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
having the same". It has 13 elements with spherical surfaces only. The focal length is 84.99 mm at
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
| 1 | 233.684 | 3.49 | 1.49666 / 81.6 | element 1 |
| 2 | -84.553 | 0.75 | air |  |
| 3 | 49.483 | 3.11 | 1.56541 / 43.8 | element 2 |
| 4 | 104.506 | 5.64 | air |  |
| 5 | -50.217 | 1.3 | 1.79893 / 47.1 | element 3 |
| 6 | -98.965 | 1.12 | air |  |
| 7 | infinity | 1.56 | air | stop |
| 8 | 194.073 | 5.7 | 1.49686 / 81.6 | element 4 |
| 9 | -23.773 | 4.33 | 1.96694 / 31.2 | element 5 |
| 10 | -33.33 | 1.5 | air |  |
| 11 | -128.218 | 2 | 1.62462 / 36.6 | element 6 |
| 12 | 49.937 | 5.24 | air |  |
| 13 | -45.877 | 1.35 | 1.99553 / 29.5 | element 7 |
| 14 | -681.146 | 3.44 | air |  |
| 15 | -71.633 | 2 | 1.79791 / 47.2 | element 8 |
| 16 | 552.891 | 1.5 | air |  |
| 17 | 167.125 | 5.36 | 1.98224 / 25.5 | element 9 |
| 18 | -40.609 | 0.8 | air |  |
| 19 | 43.922 | 5.07 | 1.52189 / 77.6 | element 10 |
| 20 | -184.563 | 9.68 | air |  |
| 21 | -33.67 | 1.5 | 1.97835 / 25.9 | element 11 |
| 22 | -102.952 | 2.15 | air |  |
| 23 | 120.486 | 7 | 1.50119 / 80.9 | element 12 |
| 24 | -38.027 | 26.47 | air |  |
| 25 | -26.405 | 1.5 | 1.84744 / 41.2 | element 13 |
| 26 | -87.288 | 16.49 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.99 | mm | 0.34 | printed | numerical embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 16.49 | mm | 0.06 | printed | numerical embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last row of the table has only the effective diameter, no distance. The last distance is the
  printed back focus, 16.49 mm; the printed total length fits.
- Real rays inside the printed effective diameters meet within 3.6 micrometers in the whole field.
- Tilt: two groups move sideways by up to 2.32 and 3.11 mm, which tilts the plane of focus. The
  table is the centered state.
- The table was read by an AI from the text of the patent and traced before it was taken.
