# Zoom lens for document scanners, 8 elements, 33.373 to 52.505 mm, f/5.51 to 7.21

- lens: US7224498B2/example-2
- source: US7224498B2
- example: Numerical Example 2, in text.md
- type: zoom lens for document scanners
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 33.373 to 52.505
- f_number: 5.51 to 7.21
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for document scanners by Canon Kabushiki Kaisha from the patent "Image reading
apparatus". It has 8 elements with spherical surfaces only. The focal length is 33.373 to 52.505 mm
at f/5.51 to 7.21. The table gives 2 positions.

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
| 1 | 33.373 | 5.51 | -0.189 | 182.895 | 25.629 | 8.546 | 15.668 |
| 2 | 52.505 | 7.21 | -0.378 | 182.837 | 2.039 | 2.186 | 45.591 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1605.402 | 2.5 | 1.834 / 37.2 | element 1 |
| 2 | 32.149 | 7.28 | air |  |
| 3 | 33.069 | 3.53 | 1.84666 / 23.8 | element 2 |
| 4 | 62.382 | d4 | air |  |
| 5 | 30.379 | 4.45 | 1.6968 / 55.5 | element 3 |
| 6 | -151.69 | 0.2 | air |  |
| 7 | 18.945 | 4.13 | 1.60311 / 60.6 | element 4 |
| 8 | 43.571 | 0.64 | air |  |
| 9 | -107.861 | 5.85 | 1.7211 / 29.2 | element 5 |
| 10 | 16.102 | 1.38 | air |  |
| 11 | infinity | 1.9 | air | stop |
| 12 | 23.48 | 5.79 | 1.48749 / 70.2 | element 6 |
| 13 | -40.624 | d13 | air |  |
| 14 | -42.72 | 5 | 1.76182 / 26.5 | element 7 |
| 15 | -29.749 | 6 | air |  |
| 16 | -14.663 | 2.5 | 1.65844 / 55.9 | element 8 |
| 17 | -30.572 | 0 | air |  |
| 18 | infinity | 0.7 | 1.51633 / 64.2 | cover glass of the sensor |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 33.373 | mm | 0.133 | printed | data of Numerical Example 2 in text.md |
| f_2 | focal length | position 2 | 52.505 | mm | 0.21 | printed | data of Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- It is a lens that reads a page: the page is near. The table prints the magnification of each
  position but not the distance to the page. The object distance and the last thickness d19 are
  calculated from the printed magnification.
- With them the way from the page to the sensor is 284.6 mm in both positions, as it must be in a
  scanner. That supports the table.
- The focal lengths and F-numbers are those for a far object.
- The table was read by an AI from the text of the patent and traced before it was taken.
