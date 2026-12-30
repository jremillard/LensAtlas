# Tilt lens, 13 elements, 131.99 mm, f/4.12

- lens: US11977323B2/embodiment-4
- source: US11977323B2
- example: Numerical embodiment 4, in text.md
- type: tilt lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 131.99
- f_number: 4.12
- half_field_deg: 9.31
- wavelength_um: 0.5876
- reading: AI

## Description

A tilt lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 13 elements with spherical surfaces only. The focal length is 131.99 mm at
f/4.12, with a half field of 9.31 degrees. It is a camera lens whose plane of focus can be tilted by
moving two lens groups sideways.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.074 | 4.63 | 1.49705 / 81.7 | element 1 |
| 2 | -118.018 | 0.5 | air |  |
| 3 | 56.147 | 4.25 | 1.49699 / 81.6 | element 2 |
| 4 | -1315.47 | 2.33 | air |  |
| 5 | -124.228 | 1.3 | 1.80028 / 45.7 | element 3 |
| 6 | 263.93 | 17.25 | air |  |
| 7 | infinity | 1.49 | air | stop |
| 8 | 141.157 | 4.45 | 1.49917 / 81.3 | element 4 |
| 9 | -29.035 | 1.75 | 1.85527 / 39.5 | element 5 |
| 10 | -44.953 | 1.5 | air |  |
| 11 | -133.399 | 2 | 1.74301 / 31 | element 6 |
| 12 | 56.852 | 3.87 | air |  |
| 13 | -57.441 | 1.3 | 1.9824 / 30.2 | element 7 |
| 14 | 717.229 | 3.43 | air |  |
| 15 | -69.333 | 2 | 1.86828 / 39 | element 8 |
| 16 | 539.412 | 1.63 | air |  |
| 17 | 174.122 | 4.69 | 1.79272 / 26.8 | element 9 |
| 18 | -35.275 | 2.1 | air |  |
| 19 | 51.343 | 7 | 1.8369 / 42.4 | element 10 |
| 20 | 461.238 | 23.95 | air |  |
| 21 | -39.555 | 1.55 | 1.98302 / 28.8 | element 11 |
| 22 | 296.008 | 1.14 | air |  |
| 23 | 69.197 | 7 | 1.57417 / 42.6 | element 12 |
| 24 | -76.652 | 20.4 | air |  |
| 25 | -30.886 | 1.5 | 1.84661 / 23.8 | element 13 |
| 26 | -48.112 | 16.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 131.99 | mm | 0.528 | printed | numerical embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 16.5 | mm | 0.06 | printed | numerical embodiment 4 in text.md |
| fa | focal length of surfaces 11 to 12 |  | -53.41 | mm | 0.21 | printed | table 1 in text.md |
| fb | focal length of surfaces 15 to 16 |  | -70.65 | mm | 0.28 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last row of the table has only the effective diameter, no distance. The last distance is the
  printed back focus, 16.5 mm; the printed total length fits.
- Real rays inside the printed effective diameters meet within 4.2 micrometers in the whole field.
- Tilt: two groups move sideways in opposite directions, group A (surfaces 11 to 12) by up to 2.33
  mm and group B (surfaces 15 to 16) by up to 3.01 mm. That tilts the plane of focus and keeps the
  picture in place. The groups were found by their printed focal lengths, -53.41 and -70.65 mm. The
  table here is the centered state.
- The table was read by an AI from the text of the patent and traced before it was taken.
