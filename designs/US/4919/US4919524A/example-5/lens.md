# Copying zoom lens, -2 to -0.5 times, 8 lenses

- lens: US4919524A/example-5
- source: US4919524A
- example: Example 5, in text.md
- type: copying lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 188.12 to 215
- f_number: 5.2 to 5.6
- half_field_deg: 14.7 to 19.1
- magnification: -2 to -0.5
- wavelength_um: 0.5876
- reading: AI

## Description

A lens with variable focal length for a copying machine, by Ricoh, from the patent "Variable focus
lens for image reproduction". Document and drum stay at the same distance (869.138 mm) while the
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
| 1 | -2 | 240.553 | 74.25 | 12.452 | 3.411 | 2.081 | 13.782 | 520.54 | 5.2 | 14.7 |
| 2 | -1 | 380.546 | 148.5 | 0.488 | 15.375 | 15.375 | 0.488 | 380.546 | 5.6 | 19.1 |
| 3 | -0.5 | 520.54 | 148.5 | 13.782 | 2.081 | 3.411 | 12.452 | 240.553 | 5.3 | 14.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -113.636 | 4.06 | 1.51823 / 59.0 |  |
| 2 | -270.526 | d2 | air |  |
| 3 | 85.133 | 15.261 | 1.78590 / 44.2 |  |
| 4 | -153.436 | 2.56 | air |  |
| 5 | -126.933 | 8.745 | 1.62004 / 36.3 |  |
| 6 | 64.564 | 3.932 | air |  |
| 7 | 204.831 | 3.601 | 1.65160 / 58.5 |  |
| 8 | -439.671 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 439.671 | 3.601 | 1.65160 / 58.5 |  |
| 11 | -204.831 | 3.932 | air |  |
| 12 | -64.564 | 8.745 | 1.62004 / 36.3 |  |
| 13 | 126.933 | 2.56 | air |  |
| 14 | 153.436 | 15.261 | 1.78590 / 44.2 |  |
| 15 | -85.133 | d15 | air |  |
| 16 | 270.526 | 4.06 | 1.51823 / 59.0 |  |
| 17 | 113.636 | image distance | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 188.12 | mm | 0.752 | printed | head of the table |
| magnification_1 | magnification | position 1 | -2 |  | 0.002 | printed | head of the table |
| image_1 | paraxial image distance from the last surface | position 1 | 520.54 | mm | 0.05 | printed | head of the table, SL |
| f_2 | focal length | position 2 | 215 | mm | 0.86 | printed | head of the table |
| magnification_2 | magnification | position 2 | -1 |  | 0.002 | printed | head of the table |
| image_2 | paraxial image distance from the last surface | position 2 | 380.546 | mm | 0.05 | printed | head of the table, SL |
| f_3 | focal length | position 3 | 188.12 | mm | 0.752 | printed | head of the table |
| magnification_3 | magnification | position 3 | -0.5 |  | 0.002 | printed | head of the table |
| image_3 | paraxial image distance from the last surface | position 3 | 240.553 | mm | 0.05 | printed | head of the table, SL |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed length from object to image, U: 869.138, 869.136, 869.138 mm. The table gives the same.
- The table was read by an AI from the text of the patent and traced before it was taken.
