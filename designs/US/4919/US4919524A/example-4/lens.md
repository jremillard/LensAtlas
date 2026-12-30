# Copying zoom lens, -2 to -0.5 times, 8 lenses

- lens: US4919524A/example-4
- source: US4919524A
- example: Example 4, in text.md
- type: copying lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 188.14 to 215
- f_number: 5.2 to 5.6
- half_field_deg: 14.6 to 19.1
- magnification: -2 to -0.5
- wavelength_um: 0.5876
- reading: AI

## Description

A lens with variable focal length for a copying machine, by Ricoh, from the patent "Variable focus
lens for image reproduction". Document and drum stay at the same distance (868.08 mm) while the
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
| 1 | -2 | 240.778 | 74.25 | 12.428 | 3.423 | 2.096 | 13.755 | 520.792 | 5.2 | 14.6 |
| 2 | -1 | 380.784 | 148.5 | 0.488 | 15.363 | 15.363 | 0.488 | 380.784 | 5.6 | 19.1 |
| 3 | -0.5 | 520.792 | 148.5 | 13.755 | 2.096 | 3.423 | 12.428 | 240.778 | 5.3 | 14.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -111.051 | 3.074 | 1.54072 / 47.2 |  |
| 2 | -243.132 | d2 | air |  |
| 3 | 86.794 | 15.12 | 1.78590 / 44.2 |  |
| 4 | -144.746 | 2.528 | air |  |
| 5 | -120.281 | 9.159 | 1.62004 / 36.3 |  |
| 6 | 66.213 | 4.385 | air |  |
| 7 | 228.198 | 3.138 | 1.65844 / 50.9 |  |
| 8 | -384.78 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 384.78 | 3.138 | 1.65844 / 50.9 |  |
| 11 | -228.198 | 4.385 | air |  |
| 12 | -66.213 | 9.159 | 1.62004 / 36.3 |  |
| 13 | 120.281 | 2.528 | air |  |
| 14 | 144.746 | 15.12 | 1.78590 / 44.2 |  |
| 15 | -86.794 | d15 | air |  |
| 16 | 243.132 | 3.074 | 1.54072 / 47.2 |  |
| 17 | 111.051 | image distance | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 188.14 | mm | 0.753 | printed | head of the table |
| magnification_1 | magnification | position 1 | -2 |  | 0.002 | printed | head of the table |
| image_1 | paraxial image distance from the last surface | position 1 | 520.792 | mm | 0.05 | printed | head of the table, SL |
| f_2 | focal length | position 2 | 215 | mm | 0.86 | printed | head of the table |
| magnification_2 | magnification | position 2 | -1 |  | 0.002 | printed | head of the table |
| image_2 | paraxial image distance from the last surface | position 2 | 380.784 | mm | 0.05 | printed | head of the table, SL |
| f_3 | focal length | position 3 | 188.14 | mm | 0.753 | printed | head of the table |
| magnification_3 | magnification | position 3 | -0.5 |  | 0.002 | printed | head of the table |
| image_3 | paraxial image distance from the last surface | position 3 | 240.778 | mm | 0.05 | printed | head of the table, SL |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed length from object to image, U: 868.08, 868.079, 868.08 mm. The table gives the same.
- The table was read by an AI from the text of the patent and traced before it was taken.
