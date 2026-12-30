# Studio camera lens, wide angle, 13 elements, 26.924 mm, f/2.8

- lens: US4249805A/table-6
- source: US4249805A
- example: TABLE 6, foreground lens, in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 26.924
- f_number: 2.8
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens to put two scenes together into one picture, by Magicam. This one films the actors in
front (wide angle, for film); a second camera with another lens films a small model as the
background, and both turn together. So that the two pictures stay in register, the entrance pupil
stands still while the lens is focused, and the size of the picture hardly changes. The last element
is the beam splitter of the camera.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d14 | d20 | d22 |
|---|---|---|---|---|
| 1 | infinity | 8.4582 | 3.56616 | 3.67792 |
| 2 | 685.8 | 6.74878 | 4.31546 | 4.63804 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 544.73094 | 16.51 | 1.548 / 45.8 | element 1 |
| 2 | 69.27596 | 19.32686 | air |  |
| 3 | 180.52796 | 8.89 | 1.734 / 51.7 | element 2 |
| 4 | 68.79844 | 7.66064 | air |  |
| 5 | 322.33108 | 8.89 | 1.734 / 51.7 | element 3 |
| 6 | 84.79282 | 22.94128 | air |  |
| 7 | -164.21862 | 6.74878 | 1.717 / 29.5 | element 4 |
| 8 | 59.51728 | 33.3756 | 1.691 / 54.8 | element 5 |
| 9 | -95.35668 | 7.19328 | air |  |
| 10 | 116.8527 | 20.3962 | 1.689 / 30.6 | element 6 |
| 11 | -151.53894 | 0.508 | air |  |
| 12 | 49.79924 | 7.62 | 1.487 / 40.4 | element 7 |
| 13 | 34.94024 | 77.79004 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 92.95892 | 4.04876 | 1.653 / 39.7 | element 8 |
| 16 | 35.32886 | 2.62382 | air |  |
| 17 | 389.98906 | 7.29742 | 1.487 / 70.4 | element 9 |
| 18 | -18.72234 | 4.04876 | 1.653 / 39.7 | element 10 |
| 19 | 37.62756 | 12.7 | 1.691 / 54.8 | element 11 |
| 20 | -44.11472 | d20 | air |  |
| 21 | 152.35174 | 11.557 | 1.620 / 63.5 | element 12 |
| 22 | -59.87288 | d22 | air |  |
| 23 | infinity | 38.1 | 1.517 / 64.2 | element 13 |
| 24 | infinity | 25.4 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26.924 | mm | 0.135 | printed | TABLE 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths in inches. They are turned into mm here (1 inch = 25.4 mm).
- The object distance of 27 inches at position 2 is taken from surface 1; the patent does not say
  from where it counts. With it the image stays in the same plane as for a far object within 0.05
  mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
