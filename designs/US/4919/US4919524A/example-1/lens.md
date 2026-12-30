# Copying zoom lens, -2 to -0.5 times, 8 lenses

- lens: US4919524A/example-1
- source: US4919524A
- example: Example 1, in text.md
- type: copying lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 188.22 to 215.01
- f_number: 5.2 to 5.6
- half_field_deg: 14.6 to 19.1
- magnification: -2 to -0.5
- wavelength_um: 0.5876
- reading: AI

## Description

A lens with variable focal length for a copying machine, by Ricoh, from the patent "Variable focus
lens for image reproduction". Document and drum stay at the same distance (868.892 mm) while the
machine enlarges or reduces. The lens is built alike on both sides of the stop, and its two inner
groups move in opposite directions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | magnification | object distance | object height | d2 | d8 | d9 | d15 | image distance | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2 | 240.587 | 74.25 | 12.758 | 3.476 | 2.114 | 14.12 | 520.701 | 5.2 | 14.6 |
| 2 | -1 | 380.645 | 148.5 | 0.499 | 15.735 | 15.735 | 0.499 | 380.645 | 5.6 | 19.1 |
| 3 | -0.5 | 520.701 | 148.5 | 14.12 | 2.114 | 3.476 | 12.758 | 240.587 | 5.3 | 14.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -108.513 | 4.687 | 1.51742 / 52.4 |  |
| 2 | -237.916 | d2 | air |  |
| 3 | 81.946 | 14.667 | 1.74400 / 44.8 |  |
| 4 | -145.549 | 2.875 | air |  |
| 5 | -119.396 | 6.75 | 1.59270 / 35.3 |  |
| 6 | 63.947 | 4.365 | air |  |
| 7 | 240.725 | 4.224 | 1.67003 / 47.3 |  |
| 8 | -390.485 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 390.485 | 4.224 | 1.67003 / 47.3 |  |
| 11 | -240.725 | 4.365 | air |  |
| 12 | -63.947 | 6.75 | 1.59270 / 35.3 |  |
| 13 | 119.396 | 2.875 | air |  |
| 14 | 145.549 | 14.667 | 1.74400 / 44.8 |  |
| 15 | -81.946 | d15 | air |  |
| 16 | 237.916 | 4.687 | 1.51742 / 52.4 |  |
| 17 | 108.513 | image distance | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 188.22 | mm | 0.753 | printed | head of the table |
| magnification_1 | magnification | position 1 | -2 |  | 0.002 | printed | head of the table |
| image_1 | paraxial image distance from the last surface | position 1 | 520.701 | mm | 0.05 | printed | head of the table, SL |
| f_2 | focal length | position 2 | 215.01 | mm | 0.86 | printed | head of the table |
| magnification_2 | magnification | position 2 | -1 |  | 0.002 | printed | head of the table |
| image_2 | paraxial image distance from the last surface | position 2 | 380.645 | mm | 0.05 | printed | head of the table, SL |
| f_3 | focal length | position 3 | 188.22 | mm | 0.753 | printed | head of the table |
| magnification_3 | magnification | position 3 | -0.5 |  | 0.002 | printed | head of the table |
| image_3 | paraxial image distance from the last surface | position 3 | 240.587 | mm | 0.05 | printed | head of the table, SL |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed length from object to image, U: 868.892, 868.895, 868.892 mm. The table gives the same.
- The table was read by an AI from the text of the patent and traced before it was taken.
