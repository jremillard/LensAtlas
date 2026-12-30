# Tilt lens, 11 elements, 84.99 mm, f/2.88

- lens: US11977323B2/embodiment-5
- source: US11977323B2
- example: Numerical embodiment 5, in text.md
- type: tilt lens
- elements: 11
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
having the same". It has 11 elements with spherical surfaces only. The focal length is 84.99 mm at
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
| 1 | 62.366 | 3 | 1.61748 / 65.3 | element 1 |
| 2 | 144.183 | 8.56 | air |  |
| 3 | 45.333 | 4.31 | 1.49758 / 82.1 | element 2 |
| 4 | -464.718 | 1.33 | air |  |
| 5 | -86.22 | 1.5 | 1.59076 / 40.3 | element 3 |
| 6 | 39.991 | 4.11 | air |  |
| 7 | infinity | 3.17 | air | stop |
| 8 | 79.012 | 6.03 | 1.68714 / 58.4 | element 4 |
| 9 | -26.163 | 1.5 | 1.61743 / 60.7 | element 5 |
| 10 | -120.376 | 1.49 | air |  |
| 11 | 122.946 | 2.55 | 1.95009 / 24.9 | element 6 |
| 12 | -159.457 | 2.14 | air |  |
| 13 | -74.419 | 1.97 | 1.69838 / 30.1 | element 7 |
| 14 | 44.411 | 5.73 | air |  |
| 15 | -41.084 | 1.49 | 1.89383 / 36.7 | element 8 |
| 16 | 209.15 | 1.51 | air |  |
| 17 | 269.634 | 4.72 | 1.93837 / 33.1 | element 9 |
| 18 | -52.635 | 5.81 | air |  |
| 19 | 64.651 | 6.01 | 1.49678 / 82.3 | element 10 |
| 20 | -60.283 | 34.77 | air |  |
| 21 | -37.306 | 1.99 | 1.78596 / 25.5 | element 11 |
| 22 | -81.756 | 16.48 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.99 | mm | 0.34 | printed | numerical embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 16.48 | mm | 0.06 | printed | numerical embodiment 5 in text.md |
| fa | focal length of surfaces 13 to 14 |  | -39.56 | mm | 0.16 | printed | table 1 in text.md |
| fb | focal length of surfaces 17 to 18 |  | 47.27 | mm | 0.19 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last row of the table has only the effective diameter, no distance. The last distance is the
  printed back focus, 16.48 mm; the printed total length fits.
- Real rays inside the printed effective diameters meet within 5.7 micrometers in the whole field.
- Tilt: two groups move sideways in opposite directions, group A (surfaces 13 to 14) by up to 2.64
  mm and group B (surfaces 17 to 18) by up to 3.05 mm. That tilts the plane of focus and keeps the
  picture in place. The groups were found by their printed focal lengths, -39.56 and 47.27 mm. The
  table here is the centered state.
- The table was read by an AI from the text of the patent and traced before it was taken.
