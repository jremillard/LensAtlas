# Zoom lens, 9 elements, 36 to 68 mm, f/3.32 to 4.6

- lens: US5559635A/table-1
- source: US5559635A
- example: Table 1 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.32 to 4.6
- half_field_deg: 31 to 17.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system capable of correcting image
position". It has 9 elements with spherical surfaces only. The focal length is 36 to 68 mm at f/3.32
to 4.6, with a half field of 31 to 17.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d21 |
|---|---|---|---|---|---|
| 1 | 36 | 3.32 | 31 | 23.261 | 43.69 |
| 2 | 51.6 | not given | not given | 8.565 | 54.61 |
| 3 | 68 | 4.6 | 17.6 | 0.386 | 66.09 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.52216 / 58.74 | plate |
| 2 | infinity | 1.2 | air |  |
| 3 | 33.177 | 1.7 | 1.72 / 50.188 | element 1 |
| 4 | 16.693 | 7.4 | air |  |
| 5 | -113.68 | 1.2 | 1.72 / 50.188 | element 2 |
| 6 | 49.947 | 0.4 | air |  |
| 7 | 28.363 | 3.6 | 1.75692 / 31.623 | element 3 |
| 8 | 130.696 | d8 | air |  |
| 9 | 37.413 | 2.5 | 1.62041 / 60.14 | element 4 |
| 10 | -64.669 | 0.1 | air |  |
| 11 | 16.727 | 4.1 | 1.6516 / 58.497 | element 5 |
| 12 | 325.097 | 1.1 | 1.65128 / 38.183 | element 6 |
| 13 | 17 | 2.5 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | -23.459 | 1.4 | 1.72825 / 28.341 | element 7 |
| 16 | -60.009 | 0.1 | air |  |
| 17 | 139.184 | 1.4 | 1.72825 / 28.341 | element 8 |
| 18 | 21.995 | 1.283 | air |  |
| 19 | 47.83 | 2.6 | 1.62004 / 36.27 | element 9 |
| 20 | -23.035 | 1.5 | air |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 43.69 | mm | 0.216 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 51.6 | mm | 0.206 | printed | Table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 54.61 | mm | 0.3096 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Table 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 66.09 | mm | 0.408 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aperture stop is the plane row at the front of the rear part of the second group, as the text
  says. Surface 21, behind the last lens, is a second diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
