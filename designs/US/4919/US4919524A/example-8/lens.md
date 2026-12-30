# Copying zoom lens, -2 to -0.5 times, 8 lenses

- lens: US4919524A/example-8
- source: US4919524A
- example: Example 8, in text.md
- type: copying lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 188.76 to 214.97
- f_number: 5.2 to 5.6
- half_field_deg: 14.6 to 19.1
- magnification: -2 to -0.5
- wavelength_um: 0.5876
- reading: AI

## Description

A lens with variable focal length for a copying machine, by Ricoh, from the patent "Variable focus
lens for image reproduction". Document and drum stay at the same distance (872.852 mm) while the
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
| 1 | -2 | 240.012 | 74.25 | 11.796 | 1.611 | 4.436 | 8.971 | 528.298 | 5.3 | 15 |
| 2 | -1 | 384.155 | 148.5 | 0.497 | 12.91 | 12.91 | 0.497 | 384.155 | 5.6 | 19.1 |
| 3 | -0.5 | 528.298 | 148.5 | 8.971 | 4.436 | 1.611 | 11.796 | 240.012 | 5.2 | 14.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -107.809 | 3.098 | 1.51742 / 52.4 |  |
| 2 | -348.448 | d2 | air |  |
| 3 | 88.6 | 16.346 | 1.78590 / 44.2 |  |
| 4 | -138.582 | 2.625 | air |  |
| 5 | -117.228 | 9.532 | 1.62004 / 36.3 |  |
| 6 | 66.746 | 3.751 | air |  |
| 7 | 210.644 | 3.512 | 1.64850 / 53.0 |  |
| 8 | -288.813 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 288.813 | 3.512 | 1.64850 / 53.0 |  |
| 11 | -210.644 | 3.751 | air |  |
| 12 | -66.746 | 9.532 | 1.62004 / 36.3 |  |
| 13 | 117.228 | 2.625 | air |  |
| 14 | 138.582 | 16.346 | 1.78590 / 44.2 |  |
| 15 | -88.6 | d15 | air |  |
| 16 | 348.448 | 3.098 | 1.51742 / 52.4 |  |
| 17 | 107.809 | image distance | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 188.76 | mm | 0.755 | printed | head of the table |
| magnification_1 | magnification | position 1 | -2 |  | 0.002 | printed | head of the table |
| image_1 | paraxial image distance from the last surface | position 1 | 528.298 | mm | 0.05 | printed | head of the table, SL |
| f_2 | focal length | position 2 | 214.97 | mm | 0.86 | printed | head of the table |
| magnification_2 | magnification | position 2 | -1 |  | 0.002 | printed | head of the table |
| image_2 | paraxial image distance from the last surface | position 2 | 384.155 | mm | 0.05 | printed | head of the table, SL |
| f_3 | focal length | position 3 | 188.76 | mm | 0.755 | printed | head of the table |
| magnification_3 | magnification | position 3 | -0.5 |  | 0.002 | printed | head of the table |
| image_3 | paraxial image distance from the last surface | position 3 | 240.012 | mm | 0.05 | printed | head of the table, SL |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed length from object to image, U: 872.852, 872.852, 872.852 mm. The table gives the same.
- The table was read by an AI from the text of the patent and traced before it was taken.
