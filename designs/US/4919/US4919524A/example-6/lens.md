# Copying zoom lens, -2 to -0.5 times, 8 lenses

- lens: US4919524A/example-6
- source: US4919524A
- example: Example 6, in text.md
- type: copying lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 188.86 to 215
- f_number: 5.2 to 5.6
- half_field_deg: 14.4 to 19.1
- magnification: -2 to -0.5
- wavelength_um: 0.5876
- reading: AI

## Description

A lens with variable focal length for a copying machine, by Ricoh, from the patent "Variable focus
lens for image reproduction". Document and drum stay at the same distance (872.647 mm) while the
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
| 1 | -2 | 247.364 | 74.25 | 8.652 | 4.229 | 0.742 | 12.139 | 524.271 | 5.2 | 14.4 |
| 2 | -1 | 385.819 | 148.5 | 0.515 | 12.366 | 12.366 | 0.515 | 385.819 | 5.6 | 19.1 |
| 3 | -0.5 | 524.271 | 148.5 | 12.139 | 0.742 | 4.229 | 8.652 | 247.364 | 5.3 | 14.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -108.261 | 3.182 | 1.51742 / 52.4 |  |
| 2 | -350.775 | d2 | air |  |
| 3 | 88.252 | 14.864 | 1.78590 / 44.2 |  |
| 4 | -143.145 | 2.851 | air |  |
| 5 | -120.173 | 9.563 | 1.62004 / 36.3 |  |
| 6 | 66.56 | 3.513 | air |  |
| 7 | 202.994 | 3.652 | 1.64850 / 53.0 |  |
| 8 | -302.076 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 302.076 | 3.652 | 1.64850 / 53.0 |  |
| 11 | -202.994 | 3.513 | air |  |
| 12 | -66.56 | 9.563 | 1.62004 / 36.3 |  |
| 13 | 120.173 | 2.851 | air |  |
| 14 | 143.145 | 14.864 | 1.78590 / 44.2 |  |
| 15 | -88.252 | d15 | air |  |
| 16 | 350.775 | 3.182 | 1.51742 / 52.4 |  |
| 17 | 108.261 | image distance | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 188.86 | mm | 0.755 | printed | head of the table |
| magnification_1 | magnification | position 1 | -2 |  | 0.002 | printed | head of the table |
| image_1 | paraxial image distance from the last surface | position 1 | 524.271 | mm | 0.05 | printed | head of the table, SL |
| f_2 | focal length | position 2 | 215 | mm | 0.86 | printed | head of the table |
| magnification_2 | magnification | position 2 | -1 |  | 0.002 | printed | head of the table |
| image_2 | paraxial image distance from the last surface | position 2 | 385.819 | mm | 0.05 | printed | head of the table, SL |
| f_3 | focal length | position 3 | 188.86 | mm | 0.755 | printed | head of the table |
| magnification_3 | magnification | position 3 | -0.5 |  | 0.002 | printed | head of the table |
| image_3 | paraxial image distance from the last surface | position 3 | 247.364 | mm | 0.05 | printed | head of the table, SL |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed length from object to image, U: 872.647, 872.651, 872.647 mm. The table gives the same.
- The table was read by an AI from the text of the patent and traced before it was taken.
