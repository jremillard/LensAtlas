# Zoom lens, 7 elements, 30.744 to 77.6 mm, f/4.11 to 5.87

- lens: US6452730B2/example-1
- source: US6452730B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 9
- object: finite
- focal_length_mm: 30.744 to 77.6
- f_number: 4.11 to 5.87
- half_field_deg: 32.4 to 15.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 7 elements with
spherical surfaces only. The focal length is 30.744 to 77.6 mm at f/4.11 to 5.87, with a half field
of 32.4 to 15.45 degrees. The table gives 9 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | magnification | object distance | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | not given | infinity | 4.11 | 32.4 | 26.39918 | 45.01049 |
| 2 | 50 | not given | infinity | not given | not given | 13.13282 | 55.37483 |
| 3 | 77.6 | not given | infinity | 5.87 | 15.45 | 0.99969 | 75.80736 |
| 4 | 34.449 | -0.03333 | 1027.7344 | not given | not given | 28.53251 | 45.01049 |
| 5 | 38.654 | -0.03333 | 1159.5785 | not given | not given | 23.14567 | 48.264 |
| 6 | 72.081 | -0.03333 | 2207.5389 | not given | not given | 2.68257 | 74.12448 |
| 7 | 30.744 | -0.12656 | 232.1795 | not given | not given | 34.49918 | 45.01049 |
| 8 | 40.406 | -0.17578 | 232.1795 | not given | not given | 21.23282 | 55.37483 |
| 9 | 56.704 | -0.27281 | 232.1795 | not given | not given | 9.09969 | 75.80736 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.9203 | 1.6 | 1.5168 / 64.1 | element 1 |
| 2 | 15.738 | 8 | air |  |
| 3 | -255.1656 | 1.5 | 1.5168 / 64.1 | element 2 |
| 4 | 29.1813 | 1.95 | air |  |
| 5 | 22.5979 | 3.3 | 1.648311 / 33.75 | element 3 |
| 6 | 43.1243 | d6 | air |  |
| 7 | 27.1438 | 3.5 | 1.5168 / 64.1 | element 4 |
| 8 | -64.2734 | 1 | air |  |
| 9 | infinity | 0.5 | air | stop |
| 10 | 20.7202 | 5.05 | 1.5168 / 64.1 | element 5 |
| 11 | -5270.4566 | 0.8 | air |  |
| 12 | -42.1766 | 3.55 | 1.7552 / 27.61 | element 6 |
| 13 | 20.5018 | 1.4 | air |  |
| 14 | -166.1397 | 2.7 | 1.74 / 28.19 | element 7 |
| 15 | -25.5209 | 3 | air |  |
| 16 | infinity | d16 | air | second, fixed stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 1, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 45.01049 | mm | 0.216 | printed | Example 1, in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 1, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 55.37483 | mm | 0.3 | printed | Example 1, in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | Example 1, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 75.80736 | mm | 0.4656 | printed | Example 1, in text.md |
| bf_4 | paraxial image from the last surface | position 4 | 45.01049 | mm | 0.006 | printed | Example 1, in text.md |
| m_4 | magnification | position 4 | -0.03333 |  | 0.00016665 | printed | Example 1, in text.md |
| bf_5 | paraxial image from the last surface | position 5 | 48.264 | mm | 0.006 | printed | Example 1, in text.md |
| m_5 | magnification | position 5 | -0.03333 |  | 0.00016665 | printed | Example 1, in text.md |
| bf_6 | paraxial image from the last surface | position 6 | 74.12448 | mm | 0.006 | printed | Example 1, in text.md |
| m_6 | magnification | position 6 | -0.03333 |  | 0.00016665 | printed | Example 1, in text.md |
| bf_7 | paraxial image from the last surface | position 7 | 45.01049 | mm | 0.006 | printed | Example 1, in text.md |
| m_7 | magnification | position 7 | -0.12656 |  | 0.0006328 | printed | Example 1, in text.md |
| bf_8 | paraxial image from the last surface | position 8 | 55.37483 | mm | 0.006 | printed | Example 1, in text.md |
| m_8 | magnification | position 8 | -0.17578 |  | 0.0008789 | printed | Example 1, in text.md |
| bf_9 | paraxial image from the last surface | position 9 | 75.80736 | mm | 0.006 | printed | Example 1, in text.md |
| m_9 | magnification | position 9 | -0.27281 |  | 0.00136405 | printed | Example 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
