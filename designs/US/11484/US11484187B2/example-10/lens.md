# Zoom lens, 7 elements, 0.96 to 1.03 mm, f/5.65 to 5.87

- lens: US11484187B2/example-10
- source: US11484187B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.96 to 1.03
- f_number: 5.65 to 5.87
- half_field_deg: 56.15 to 43
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Endoscope objective optical system". It has 7
elements with spherical surfaces only. The focal length is 0.96 to 1.03 mm at f/5.65 to 5.87, with a
half field of 56.15 to 43 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d8 | d11 |
|---|---|---|---|---|---|---|
| 1 | 0.96 | 5.65 | 56.15 | 12.5 | 0.17 | 0.6 |
| 2 | 1.03 | 5.87 | 43 | 2.85 | 0.44 | 0.33 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | 1.77066 / 71.8 | element 1 |
| 2 | 0.703 | 0.54 | air |  |
| 3 | infinity | 0.3 | 1.523 / 65.1 |  |
| 4 | infinity | 0.08 | air |  |
| 5 | -4.995 | 0.56 | 1.75844 / 52.3 | element 2 |
| 6 | -2.256 | 0.08 | air |  |
| 7 | 2.593 | 0.77 | 1.75844 / 52.3 | element 3 |
| 8 | -2.107 | d8 | air |  |
| 9 | infinity | 0.03 | air | stop |
| 10 | infinity | 0.68 | 1.85504 / 23.8 | element 4 |
| 11 | 1.381 | d11 | air |  |
| 12 | 2.593 | 0.48 | 1.88815 / 40.8 | element 5 |
| 13 | infinity | 0.08 | air |  |
| 14 | 1.581 | 0.9 | 1.69979 / 55.5 | element 6 |
| 15 | -1.581 | 0.3 | 2.01169 / 28.3 | element 7 |
| 16 | infinity | 0.38 | air |  |
| 17 | infinity | 0.4 | 1.51825 / 64.1 |  |
| 18 | infinity | 0.02 | 1.515 / 64 |  |
| 19 | infinity | 0.5 | 1.6135 / 50.5 |  |
| 20 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.96 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 56.15 deg, position 1 | 0.754 | mm | 0.0151 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 1.03 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 43.0 deg, position 2 | 0.754 | mm | 0.0151 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, distance to the image, object distance.
- Normal and magnified observation are for the printed object distances OBJ 12.5 and 2.85; the image
  plane follows the last plate directly. The printed ω values are full angles of view, so half of
  each is used.
- **Doubtful value** `ih_2` (calculated 0.770781): printed IH 0.754; the ray at half the printed
  angle lands at 0.771 from the 2.85 object distance.
