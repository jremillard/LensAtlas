# Zoom lens, 9 elements, 31.84 to 68 mm, f/3.62 to 5.63

- lens: US5721642A/embodiment-17
- source: US5721642A
- example: Embodiment 17 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 31.84 to 68
- f_number: 3.62 to 5.63
- half_field_deg: 32.565 to 17.575
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 9 elements with spherical
surfaces only. The focal length is 31.84 to 68 mm at f/3.62 to 5.63, with a half field of 32.565 to
17.575 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image.

| position | focal length | object distance | F-number | half field (deg) | d6 | d11 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | infinity | 3.62 | 32.565 | 27.81068 | 9.12937 | 44.77616 |
| 2 | 50 | infinity | 4.5 | 23.57 | 12.47948 | 13.42177 | 55.81934 |
| 3 | 68 | infinity | 5.63 | 17.575 | 2.00008 | 9.64957 | 70.06264 |
| 4 | 31.84 | 377.0838 | not given | not given | 33.94051 | 2.99954 | 44.77579 |
| 5 | 43.498 | 377.0794 | not given | not given | 18.30951 | 7.59174 | 55.81864 |
| 6 | 56.78 | 377.0877 | not given | not given | 7.96204 | 3.68761 | 70.06107 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.1721 | 1.7 | 1.7481 / 52.3 | element 1 |
| 2 | 18.7358 | 9 | air |  |
| 3 | -1028.3813 | 1.2 | 1.7481 / 52.3 | element 2 |
| 4 | 58.6589 | 0.5 | air |  |
| 5 | 28.5391 | 3.6 | 1.79504 / 28.6 | element 3 |
| 6 | 61.5275 | d6 | air |  |
| 7 | 34.2399 | 4 | 1.6516 / 58.5 | element 4 |
| 8 | -23.8972 | 1 | 1.60342 / 38 | element 5 |
| 9 | 300.7253 | 1 | air |  |
| 10 | 18.1228 | 1 | 1.75692 / 31.6 | element 6 |
| 11 | 15.5482 | d11 | air |  |
| 12 | infinity | 0.2 | air | stop |
| 13 | 18.7977 | 4 | 1.7495 / 35.2 | element 7 |
| 14 | 45.2035 | 1.5 | air |  |
| 15 | -292.0245 | 6 | 1.72825 / 28.3 | element 8 |
| 16 | 18.1901 | 2 | air |  |
| 17 | 40.3435 | 4.5 | 1.717 / 48 | element 9 |
| 18 | -63.6092 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 17 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 17 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The near positions: the patent prints the distance from the object to the image plane. The object
  distance from surface 1 is calculated from it. The traced image then falls on the same plane as at
  infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
