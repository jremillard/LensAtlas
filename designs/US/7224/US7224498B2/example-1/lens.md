# Zoom lens for document scanners, 8 elements, 31.67 to 49.85 mm, f/5.41 to 7.06

- lens: US7224498B2/example-1
- source: US7224498B2
- example: Numerical Example 1, in text.md
- type: zoom lens for document scanners
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 31.67 to 49.85
- f_number: 5.41 to 7.06
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for document scanners by Canon Kabushiki Kaisha from the patent "Image reading
apparatus". It has 8 elements with spherical surfaces only. The focal length is 31.67 to 49.85 mm at
f/5.41 to 7.06. The table gives 2 positions.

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
| 1 | 31.67 | 5.41 | -0.189 | 172.139 | 25.331 | 7.041 | 14.67 |
| 2 | 49.85 | 7.06 | -0.378 | 172.131 | 2.013 | 1.613 | 43.447 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3718.199 | 2 | 1.834 / 37.2 | element 1 |
| 2 | 29.332 | 6.92 | air |  |
| 3 | 31.269 | 3.69 | 1.84666 / 23.8 | element 2 |
| 4 | 59.256 | d4 | air |  |
| 5 | 25.443 | 3.44 | 1.58913 / 61.1 | element 3 |
| 6 | -142.037 | 0.2 | air |  |
| 7 | 17.326 | 3.25 | 1.60311 / 60.6 | element 4 |
| 8 | 45.871 | 0.56 | air |  |
| 9 | -149.911 | 5.82 | 1.6727 / 32.1 | element 5 |
| 10 | 13.299 | 1.8 | air |  |
| 11 | infinity | 0.32 | air | stop |
| 12 | 18.091 | 3.42 | 1.48749 / 70.2 | element 6 |
| 13 | -56.815 | d13 | air |  |
| 14 | -33.7 | 6.04 | 1.80518 / 25.4 | element 7 |
| 15 | -24.938 | 6.87 | air |  |
| 16 | -12.702 | 4.7 | 1.74949 / 35.3 | element 8 |
| 17 | -24 | -0.2 | air |  |
| 18 | infinity | 0.7 | 1.51633 / 64.2 | cover glass of the sensor |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.67 | mm | 0.127 | printed | data of Numerical Example 1 in text.md |
| f_2 | focal length | position 2 | 49.85 | mm | 0.199 | printed | data of Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- It is a lens that reads a page: the page is near. The table prints the magnification of each
  position but not the distance to the page. The object distance and the last thickness d19 are
  calculated from the printed magnification.
- With them the way from the page to the sensor is 268.7 mm in both positions, as it must be in a
  scanner. That supports the table.
- The focal lengths and F-numbers are those for a far object.
- D17 is printed as -0.20: the edge of the last lens reaches past its middle, and the plane cover
  glass stands beside it.
- The table was read by an AI from the text of the patent and traced before it was taken.
