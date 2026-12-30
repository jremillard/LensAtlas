# Zoom lens, 10 elements, 35.82 to 78 mm, f/4.1 to 6.01

- lens: US5721642A/embodiment-11
- source: US5721642A
- example: Embodiment 11 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 35.82 to 78
- f_number: 4.1 to 6.01
- half_field_deg: 29.04 to 15.385
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 10 elements with spherical
surfaces only. The focal length is 35.82 to 78 mm at f/4.1 to 6.01, with a half field of 29.04 to
15.385 degrees. The table gives 6 positions.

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

| position | focal length | object distance | F-number | half field (deg) | d6 | d11 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 41 | infinity | 4.1 | 29.04 | 29.8535 | 10.00955 | 6.99989 | 40.03643 |
| 2 | 55 | infinity | 4.82 | 21.645 | 16.02182 | 14.11697 | 16.72415 | 40.03681 |
| 3 | 78 | infinity | 6.01 | 15.385 | 3.99996 | 10.05648 | 32.8065 | 40.03756 |
| 4 | 35.82 | 370.848 | not given | not given | 36.05087 | 3.81218 | 6.99989 | 40.03637 |
| 5 | 47.011 | 370.8476 | not given | not given | 21.92996 | 8.20883 | 16.72415 | 40.03679 |
| 6 | 62.609 | 370.8469 | not given | not given | 10.04931 | 4.00713 | 32.8065 | 40.03764 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.1797 | 1.7 | 1.6516 / 58.5 | element 1 |
| 2 | 19.0753 | 9 | air |  |
| 3 | -102.6072 | 1.2 | 1.6968 / 55.6 | element 2 |
| 4 | -402.8601 | 0.5 | air |  |
| 5 | 23.8515 | 3.6 | 1.69895 / 30 | element 3 |
| 6 | 30.4342 | d6 | air |  |
| 7 | 26.5142 | 4 | 1.6228 / 57 | element 4 |
| 8 | -45 | 1 | 1.67163 / 38.8 | element 5 |
| 9 | 3813.9157 | 1 | air |  |
| 10 | 18.6686 | 1 | 1.90265 / 35.7 | element 6 |
| 11 | 15.1761 | d11 | air |  |
| 12 | infinity | 0 | air | stop |
| 13 | 15.9858 | 4 | 1.552 / 49.7 | element 7 |
| 14 | 138.2929 | 1.5 | air |  |
| 15 | -153.5728 | 6 | 1.7495 / 35.2 | element 8 |
| 16 | 15.3828 | 2 | air |  |
| 17 | 27.3218 | 4.5 | 1.67003 / 47.2 | element 9 |
| 18 | -89.4819 | d18 | air |  |
| 19 | 355.8635 | 1.2526 | 1.64 / 60 | element 10 |
| 20 | 124.5345 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41 | mm | 0.164 | printed | Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The near positions: the patent prints the distance from the object to the image plane. The object
  distance from surface 1 is calculated from it. The traced image then falls on the same plane as at
  infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
