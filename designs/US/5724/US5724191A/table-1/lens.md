# Enlarging lens, 7 elements, 44.69 mm, f/4.2

- lens: US5724191A/table-1
- source: US5724191A
- example: Table 1 in text.md
- type: enlarging lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 44.69
- f_number: 4.2
- half_field_deg: 16.98
- wavelength_um: 0.5876
- reading: AI

## Description

A enlarging lens by Eastman Kodak Company from the patent "Enlarging lens with a large working
distance". It has 7 elements with spherical surfaces only. The focal length is 44.69 mm at f/4.2,
with a half field of 16.98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.98 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.2268 | 2.478 | 1.517 / 64.2 | element 1 |
| 2 | 15.4914 | 3 | air |  |
| 3 | 20.9492 | 4.063 | 1.735 / 41.6 | element 2 |
| 4 | 78.3486 | 0.2 | air |  |
| 5 | 17.5736 | 2 | 1.613 / 44.3 | element 3 |
| 6 | 8.4996 | 3.45 | 1.62 / 63.5 | element 4 |
| 7 | 13.7542 | 3.505 | air |  |
| 8 | infinity | 2.075 | air | stop |
| 9 | -14.5565 | 1.009 | 1.613 / 44.3 | element 5 |
| 10 | 15.8029 | 4.579 | 1.62 / 63.5 | element 6 |
| 11 | -15.8029 | 0.211 | air |  |
| 12 | 81.67 | 2.502 | 1.62 / 60.3 | element 7 |
| 13 | -52.5273 | 44.93 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.69 | mm | 0.179 | printed | Table 1 in text.md |
| bf | paraxial focus from the last surface |  | 44.93 | mm | 0.26814 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Used at a magnification of 1/10.66 (from print to negative): print at 497.77, negative at 49.12
  from the last surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
