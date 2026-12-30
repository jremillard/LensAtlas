# Copying zoom lens, -2 to -0.5 times, 8 lenses

- lens: US4919524A/example-7
- source: US4919524A
- example: Example 7, in text.md
- type: copying lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 188.88 to 215
- f_number: 5.2 to 5.6
- half_field_deg: 14.7 to 19.1
- magnification: -2 to -0.5
- wavelength_um: 0.5876
- reading: AI

## Description

A lens with variable focal length for a copying machine, by Ricoh, from the patent "Variable focus
lens for image reproduction". Document and drum stay at the same distance (874.065 mm) while the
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
| 1 | -2 | 244.047 | 74.25 | 10.434 | 1.492 | 1.492 | 10.434 | 527.365 | 5.2 | 14.7 |
| 2 | -1 | 385.707 | 148.5 | 0.517 | 11.409 | 11.409 | 0.517 | 385.707 | 5.6 | 19.1 |
| 3 | -0.5 | 527.365 | 148.5 | 10.434 | 1.492 | 1.492 | 10.434 | 244.047 | 5.2 | 14.7 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -109.004 | 3.277 | 1.51742 / 52.4 |  |
| 2 | -355.653 | d2 | air |  |
| 3 | 89.357 | 16.227 | 1.78590 / 44.2 |  |
| 4 | -142.284 | 2.768 | air |  |
| 5 | -120.518 | 9.599 | 1.62004 / 36.3 |  |
| 6 | 66.854 | 3.875 | air |  |
| 7 | 196.658 | 3.654 | 1.64850 / 53.0 |  |
| 8 | -316.251 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 316.251 | 3.654 | 1.64850 / 53.0 |  |
| 11 | -196.658 | 3.875 | air |  |
| 12 | -66.854 | 9.599 | 1.62004 / 36.3 |  |
| 13 | 120.518 | 2.768 | air |  |
| 14 | 142.284 | 16.227 | 1.78590 / 44.2 |  |
| 15 | -89.357 | d15 | air |  |
| 16 | 355.653 | 3.277 | 1.51742 / 52.4 |  |
| 17 | 109.004 | image distance | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 188.88 | mm | 0.756 | printed | head of the table |
| magnification_1 | magnification | position 1 | -2 |  | 0.002 | printed | head of the table |
| image_1 | paraxial image distance from the last surface | position 1 | 527.365 | mm | 0.05 | printed | head of the table, SL |
| f_2 | focal length | position 2 | 215 | mm | 0.86 | printed | head of the table |
| magnification_2 | magnification | position 2 | -1 |  | 0.002 | printed | head of the table |
| image_2 | paraxial image distance from the last surface | position 2 | 385.707 | mm | 0.05 | printed | head of the table, SL |
| f_3 | focal length | position 3 | 188.88 | mm | 0.756 | printed | head of the table |
| magnification_3 | magnification | position 3 | -0.5 |  | 0.002 | printed | head of the table |
| image_3 | paraxial image distance from the last surface | position 3 | 244.047 | mm | 0.05 | printed | head of the table, SL |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed length from object to image, U: 874.065, 874.065, 874.065 mm. The table gives the same.
- The table was read by an AI from the text of the patent and traced before it was taken.
