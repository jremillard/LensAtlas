# Zoom lens for document scanners, 8 elements, 36.529 to 52.057 mm, f/5.03 to 6.87

- lens: US7224498B2/example-3
- source: US7224498B2
- example: Numerical Example 3, in text.md
- type: zoom lens for document scanners
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 36.529 to 52.057
- f_number: 5.03 to 6.87
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for document scanners by Canon Kabushiki Kaisha from the patent "Image reading
apparatus". It has 8 elements with spherical surfaces only. The focal length is 36.529 to 52.057 mm
at f/5.03 to 6.87. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | magnification | object distance | d4 | d13 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 36.529 | 5.03 | -0.189 | 207.286 | 19.898 | 11.968 | 16.454 |
| 2 | 52.057 | 6.87 | -0.321 | 207.38 | 2.279 | 7.66 | 38.377 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1605.856 | 2.5 | 1.834 / 37.2 | element 1 |
| 2 | 32.222 | 6.53 | air |  |
| 3 | 32.095 | 3.21 | 1.84666 / 23.8 | element 2 |
| 4 | 59.983 | d4 | air |  |
| 5 | 35.463 | 3.16 | 1.6968 / 55.5 | element 3 |
| 6 | -122.786 | 0.2 | air |  |
| 7 | 19.47 | 3.58 | 1.60311 / 60.6 | element 4 |
| 8 | 47.777 | 1 | air |  |
| 9 | -92.035 | 6.47 | 1.69895 / 30.1 | element 5 |
| 10 | 17.159 | 1.54 | air |  |
| 11 | infinity | 2.37 | air | stop |
| 12 | 23.6 | 6.41 | 1.48749 / 70.2 | element 6 |
| 13 | -36.917 | d13 | air |  |
| 14 | -109.559 | 3.55 | 1.69895 / 30.1 | element 7 |
| 15 | -56.19 | 3.45 | air |  |
| 16 | -14.456 | 4.04 | 1.51633 / 64.2 | element 8 |
| 17 | -38.523 | 0 | air |  |
| 18 | infinity | 0.7 | 1.51633 / 64.2 | cover glass of the sensor |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.529 | mm | 0.146 | printed | data of Numerical Example 3 in text.md |
| f_2 | focal length | position 2 | 52.057 | mm | 0.208 | printed | data of Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- It is a lens that reads a page: the page is near. The table prints the magnification of each
  position but not the distance to the page. The object distance and the last thickness d19 are
  calculated from the printed magnification.
- With them the way from the page to the sensor is 304.3 mm in both positions, as it must be in a
  scanner. That supports the table.
- The focal lengths and F-numbers are those for a far object.
- The table was read by an AI from the text of the patent and traced before it was taken.
