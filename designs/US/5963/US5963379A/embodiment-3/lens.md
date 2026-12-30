# Zoom lens, 7 elements, 28.5 to 58.8 mm, f/3.5 to 5.3

- lens: US5963379A/embodiment-3
- source: US5963379A
- example: TABLE 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.5 to 58.8
- f_number: 3.5 to 5.3
- half_field_deg: 32.2 to 16.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Compact zoom lens". It has 7 elements with
spherical surfaces only. The focal length is 28.5 to 58.8 mm at f/3.5 to 5.3, with a half field of
32.2 to 16.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d18 |
|---|---|---|---|---|---|
| 1 | 28.5 | 3.5 | 32.2 | 21.9458 | 37.32219 |
| 2 | 42 | not given | not given | 8.86408 | 47.10895 |
| 3 | 58.8 | 5.3 | 16.15 | 0.97352 | 59.28804 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.6 | air |  |
| 2 | infinity | 2 | 1.5168 / 64.1 |  |
| 3 | infinity | 1 | air |  |
| 4 | 25.5 | 1.5 | 1.80384 / 33.89 | element 1 |
| 5 | 14.3512 | 6.5 | air |  |
| 6 | -132.5599 | 1.5 | 1.796681 / 45.37 | element 2 |
| 7 | 39.6362 | 1 | air |  |
| 8 | 25.4667 | 3.5 | 1.804581 / 25.5 | element 3 |
| 9 | 98.0332 | d9 | air |  |
| 10 | 23.956 | 2.5 | 1.61272 / 58.54 | element 4 |
| 11 | -129.8146 | 1 | air |  |
| 12 | infinity | 0.7 | air | stop |
| 13 | 15.9243 | 4.276 | 1.65844 / 50.84 | element 5 |
| 14 | 106.6488 | 1 | air |  |
| 15 | -56.7662 | 1.2 | 1.7552 / 27.61 | element 6 |
| 16 | 13.713 | 1.7 | air |  |
| 17 | -182.3408 | 2.5 | 1.60342 / 38.63 | element 7 |
| 18 | -20.1835 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.5 | mm | 0.114 | printed | TABLE 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37.32219 | mm | 0.171 | printed | TABLE 3 in text.md |
| f_2 | focal length | position 2 | 42 | mm | 0.168 | printed | TABLE 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 47.10895 | mm | 0.252 | printed | TABLE 3 in text.md |
| f_3 | focal length | position 3 | 58.8 | mm | 0.235 | printed | TABLE 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 59.28804 | mm | 0.3528 | printed | TABLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The largest focal length is printed as 55.8 in the heading and as 58.8 in the table. The table is
  right.
- Surfaces 2 and 3 are a filter in front of the lens. Surface 1 is printed as (FL) and has no glass;
  it is probably the rim of the filter mount.
- The patent also prints the spaces for a near object; they are in text.md.
- The table was read by an AI from the text of the patent and traced before it was taken.
