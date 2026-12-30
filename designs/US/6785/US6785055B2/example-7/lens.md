# Zoom lens, 12 elements, 32.5 to 44 mm, f/2.5 to 2.43

- lens: US6785055B2/example-7
- source: US6785055B2
- example: Example 7 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 32.5 to 44
- f_number: 2.5 to 2.43
- half_field_deg: 16.8 to 22.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co. Ltd. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 32.5 to 44 mm at f/2.5 to 2.43, with a half field of
16.8 to 22.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d9 | d11 | d14 | d19 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 44 | 2.5 | 16.8 | 4 | 0.5 | 12.5 | 4.5 | 9 | 0.574 |
| 2 | 37.395 | 2.46 | 19.6 | 6.66 | 2.44 | 7.159 | 9.441 | 4.8 | 0.574 |
| 3 | 32.5 | 2.43 | 22.3 | 9.388 | 4.312 | 3.133 | 12.867 | 0.8 | 0.574 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 168.556 | 4.7 | 1.713 | element 1 |
| 2 | -168.556 | 0.2 | air |  |
| 3 | 81.445 | 2 | 1.58913 | element 2 |
| 4 | 27.995 | 15.2 | air |  |
| 5 | -29.718 | 1.6 | 1.58913 | element 3 |
| 6 | 153.249 | d6 | air |  |
| 7 | -322.127 | 6 | 1.7725 | element 4 |
| 8 | -25.133 | 1.6 | 1.71736 | element 5 |
| 9 | -46.129 | d9 | air |  |
| 10 | 42.357 | 4.8 | 1.7725 | element 6 |
| 11 | -225.222 | d11 | air |  |
| 12 | infinity | 8 | air | stop |
| 13 | -43.916 | 1.5 | 1.48749 | element 7 |
| 14 | 43.916 | d14 | air |  |
| 15 | -1155.095 | 6 | 1.618 | element 8 |
| 16 | -45.884 | 1.6 | 1.80518 | element 9 |
| 17 | 104.016 | 3 | air |  |
| 18 | 784.394 | 7.2 | 1.4931 | element 10 |
| 19 | -34.259 | d19 | air |  |
| 20 | 93.617 | 5 | 1.5168 | element 11 |
| 21 | -93.617 | 0.3 | air |  |
| 22 | 45.495 | 4.6 | 1.713 | element 12 |
| 23 | 117.54 | 12.9 | air |  |
| 24 | infinity | 25 | 1.5168 | filter or cover plate |
| 25 | infinity | 4.2 | air |  |
| 26 | infinity | 2.75 | 1.50847 | filter or cover plate |
| 27 | infinity | d27 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 44 | mm | 0.176 | printed | Example 7 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.574 | mm | 0.03 | printed | Example 7 in text.md |
| f_2 | focal length | position 2 | 37.395 | mm | 0.15 | printed | Example 7 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.574 | mm | 0.03 | printed | Example 7 in text.md |
| f_3 | focal length | position 3 | 32.5 | mm | 0.13 | printed | Example 7 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.574 | mm | 0.03 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected, probably faults of the text and not of the printed page: d11 at position 3:
  3.133 (the text has -3.133). Only with these numbers does the lens have the printed powers of its
  groups (Table 17), the printed focal lengths and the printed distance to the image at all three
  positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
