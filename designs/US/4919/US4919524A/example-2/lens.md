# Copying zoom lens, -2 to -0.5 times, 8 lenses

- lens: US4919524A/example-2
- source: US4919524A
- example: Example 2, in text.md
- type: copying lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 188.85 to 215
- f_number: 5.2 to 5.6
- half_field_deg: 14.6 to 19.1
- magnification: -2 to -0.5
- wavelength_um: 0.5876
- reading: AI

## Description

A lens with variable focal length for a copying machine, by Ricoh, from the patent "Variable focus
lens for image reproduction". Document and drum stay at the same distance (872.516 mm) while the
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
| 1 | -2 | 244.484 | 74.25 | 9.882 | 2.997 | 1.956 | 10.923 | 525.851 | 5.2 | 14.6 |
| 2 | -1 | 385.167 | 148.5 | 0.515 | 12.364 | 12.364 | 0.515 | 385.167 | 5.6 | 19.1 |
| 3 | -0.5 | 525.851 | 148.5 | 10.923 | 1.956 | 2.997 | 9.882 | 244.484 | 5.2 | 14.7 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -109.468 | 3.194 | 1.51742 / 52.4 |  |
| 2 | -363.763 | d2 | air |  |
| 3 | 87.854 | 15.214 | 1.78590 / 44.2 |  |
| 4 | -147.053 | 2.91 | air |  |
| 5 | -122.331 | 9.561 | 1.62004 / 36.3 |  |
| 6 | 66.659 | 3.829 | air |  |
| 7 | 212.096 | 3.503 | 1.64850 / 53.0 |  |
| 8 | -284.721 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 284.721 | 3.503 | 1.64850 / 53.0 |  |
| 11 | -212.096 | 3.829 | air |  |
| 12 | -66.659 | 9.561 | 1.62004 / 36.3 |  |
| 13 | 122.331 | 2.91 | air |  |
| 14 | 147.053 | 15.214 | 1.78590 / 44.2 |  |
| 15 | -87.854 | d15 | air |  |
| 16 | 363.763 | 3.194 | 1.51742 / 52.4 |  |
| 17 | 109.468 | image distance | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 188.85 | mm | 0.755 | printed | head of the table |
| magnification_1 | magnification | position 1 | -2 |  | 0.002 | printed | head of the table |
| image_1 | paraxial image distance from the last surface | position 1 | 525.851 | mm | 0.05 | printed | head of the table, SL |
| f_2 | focal length | position 2 | 215 | mm | 0.86 | printed | head of the table |
| magnification_2 | magnification | position 2 | -1 |  | 0.002 | printed | head of the table |
| image_2 | paraxial image distance from the last surface | position 2 | 385.167 | mm | 0.05 | printed | head of the table, SL |
| f_3 | focal length | position 3 | 188.85 | mm | 0.755 | printed | head of the table |
| magnification_3 | magnification | position 3 | -0.5 |  | 0.002 | printed | head of the table |
| image_3 | paraxial image distance from the last surface | position 3 | 244.484 | mm | 0.05 | printed | head of the table, SL |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed length from object to image, U: 872.516, 872.513, 872.516 mm. The table gives the same.
- The table was read by an AI from the text of the patent and traced before it was taken.
