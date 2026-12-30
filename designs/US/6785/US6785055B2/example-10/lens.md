# Zoom lens, 14 elements, 26.5 to 30.7 mm, f/2.48 to 2.5

- lens: US6785055B2/example-10
- source: US6785055B2
- example: Example 10 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 26.5 to 30.7
- f_number: 2.48 to 2.5
- half_field_deg: 23.4 to 26.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co. Ltd. from the patent "Zoom lens system". It has 14 elements with
spherical surfaces only. The focal length is 26.5 to 30.7 mm at f/2.48 to 2.5, with a half field of
23.4 to 26.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d11 | d13 | d18 | d24 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 30.7 | 2.48 | 23.4 | 4 | 3 | 12 | 16.4 | 6.2 | 0.544 |
| 2 | 28.552 | 2.49 | 25 | 3.729 | 8.425 | 6.846 | 19.143 | 3.457 | 0.544 |
| 3 | 26.5 | 2.5 | 26.65 | 3.688 | 13.622 | 1.69 | 22 | 0.6 | 0.544 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.058 | 2.4 | 1.713 | element 1 |
| 2 | 33.084 | 7.5 | air |  |
| 3 | 169.68 | 5.4 | 1.744 | element 2 |
| 4 | -83.378 | 0.2 | air |  |
| 5 | 95.571 | 1.8 | 1.713 | element 3 |
| 6 | 28.321 | 11.8 | air |  |
| 7 | -26.153 | 1.7 | 1.713 | element 4 |
| 8 | -48.98 | d8 | air |  |
| 9 | -46.41 | 1.8 | 1.71736 | element 5 |
| 10 | 145.725 | 8.5 | 1.7725 | element 6 |
| 11 | -35.976 | d11 | air |  |
| 12 | 52.776 | 5 | 1.805 | element 7 |
| 13 | -3005.892 | d13 | air |  |
| 14 | 93.398 | 1.4 | 1.62041 | element 8 |
| 15 | 21.695 | 2.1 | air |  |
| 16 | 25.925 | 2.8 | 1.80518 | element 9 |
| 17 | 41.165 | 4.8 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 302.837 | 8.2 | 1.4931 | element 10 |
| 20 | -27.451 | 1.2 | air |  |
| 21 | -29.332 | 1.9 | 1.74 | element 11 |
| 22 | 102.243 | 4.6 | air |  |
| 23 | -208.87 | 6.9 | 1.4931 | element 12 |
| 24 | -42.466 | d24 | air |  |
| 25 | 328.754 | 7.6 | 1.4931 | element 13 |
| 26 | -56.545 | 0.2 | air |  |
| 27 | 68.314 | 7.9 | 1.4931 | element 14 |
| 28 | -160.366 | 27.6 | air |  |
| 29 | infinity | 26 | 1.5168 | filter or cover plate |
| 30 | infinity | 5 | air |  |
| 31 | infinity | 3 | 1.50847 | filter or cover plate |
| 32 | infinity | d32 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.7 | mm | 0.123 | printed | Example 10 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.544 | mm | 0.03 | printed | Example 10 in text.md |
| f_2 | focal length | position 2 | 28.552 | mm | 0.114 | printed | Example 10 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.544 | mm | 0.03 | printed | Example 10 in text.md |
| f_3 | focal length | position 3 | 26.5 | mm | 0.106 | printed | Example 10 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.544 | mm | 0.03 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
