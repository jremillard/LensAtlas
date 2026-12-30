# Tilt lens, 16 elements, 229.54 mm, f/4.12

- lens: US11977323B2/embodiment-3
- source: US11977323B2
- example: Numerical embodiment 3, in text.md
- type: tilt lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 229.54
- f_number: 4.12
- half_field_deg: 5.38
- wavelength_um: 0.5876
- reading: AI

## Description

A tilt lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 16 elements with spherical surfaces only. The focal length is 229.54 mm at
f/4.12, with a half field of 5.38 degrees. It is a camera lens whose plane of focus can be tilted by
moving two lens groups sideways.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.641 | 6.05 | 1.49699 / 84.7 | element 1 |
| 2 | -548.554 | 2.21 | air |  |
| 3 | 135.263 | 7.02 | 1.4975 / 85 | element 2 |
| 4 | -167.307 | 1.57 | air |  |
| 5 | -160.894 | 7.01 | 1.75516 / 51.7 | element 3 |
| 6 | 1421.563 | 50.02 | air |  |
| 7 | infinity | 5.44 | air | stop |
| 8 | 63.547 | 4.93 | 1.49627 / 83.5 | element 4 |
| 9 | -46.639 | 1.86 | 1.92526 / 34.1 | element 5 |
| 10 | -81.616 | 1.46 | air |  |
| 11 | 100.688 | 2.2 | 1.93633 / 33.3 | element 6 |
| 12 | 44.665 | 4.14 | air |  |
| 13 | -48.73 | 1.41 | 2.00402 / 29.2 | element 7 |
| 14 | 91.545 | 1.22 | air |  |
| 15 | 49.364 | 1.2 | 1.81179 / 41.2 | element 8 |
| 16 | 29.278 | 3.67 | 1.84683 / 23.7 | element 9 |
| 17 | 114.544 | 3.43 | air |  |
| 18 | -69.247 | 1.37 | 1.82078 / 44.5 | element 10 |
| 19 | 103.757 | 3.3 | air |  |
| 20 | -44.103 | 1.88 | 1.92015 / 34.6 | element 11 |
| 21 | infinity | 1.14 | air |  |
| 22 | 129.405 | 7.4 | 1.66018 / 36.6 | element 12 |
| 23 | -26.828 | 0.96 | air |  |
| 24 | 53.821 | 7.02 | 1.74935 / 27.5 | element 13 |
| 25 | -100.232 | 7.24 | air |  |
| 26 | -32.032 | 1.42 | 2.00278 / 25.5 | element 14 |
| 27 | -134.744 | 0.98 | air |  |
| 28 | 185.026 | 7.01 | 1.49558 / 81.7 | element 15 |
| 29 | -39.709 | 50.01 | air |  |
| 30 | -25.328 | 1.46 | 2.00029 / 25.4 | element 16 |
| 31 | -28.866 | 44 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 229.54 | mm | 0.918 | printed | numerical embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 44 | mm | 0.06 | printed | numerical embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last row of the table has only the effective diameter, no distance. The last distance is the
  printed back focus, 44 mm; the printed total length fits.
- Real rays inside the printed effective diameters meet within 7.8 micrometers in the whole field.
- Tilt: two groups move sideways by up to 1.31 and 1.33 mm, which tilts the plane of focus. The
  table is the centered state.
- The table was read by an AI from the text of the patent and traced before it was taken.
