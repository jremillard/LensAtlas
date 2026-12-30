# Studio camera lens, wide angle, 12 elements, 18.491 mm, f/2.8

- lens: US4249805A/table-2
- source: US4249805A
- example: TABLE 2, foreground lens, in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 18.491
- f_number: 2.8
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens to put two scenes together into one picture, by Magicam. This one films the actors in
front (wide angle, for television); a second camera with another lens films a small model as the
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

| position | object distance | d14 | d21 |
|---|---|---|---|
| 1 | infinity | 31.24962 | 13.208 |
| 2 | 703.58 | 30.76956 | 13.68806 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 182.57774 | 7.62 | 1.613 / 57.4 | element 1 |
| 2 | 43.90136 | 13.13688 | air |  |
| 3 | -1768.90172 | 4.572 | 1.613 / 57.4 | element 2 |
| 4 | 58.41492 | 11.90752 | air |  |
| 5 | -125.63856 | 4.572 | 1.613 / 57.4 | element 3 |
| 6 | 104.24922 | 7.23138 | air |  |
| 7 | 122.72772 | 4.572 | 1.755 / 27.6 | element 4 |
| 8 | 51.43246 | 32.48914 | 1.702 / 41.0 | element 5 |
| 9 | -82.36712 | 0.635 | air |  |
| 10 | 69.09054 | 18.17624 | 1.639 / 55.4 | element 6 |
| 11 | -270.79956 | 9.72058 | air |  |
| 12 | 83.92414 | 6.096 | 1.678 / 55.2 | element 7 |
| 13 | 29.95168 | 79.39786 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 76.86548 | 3.81 | 1.755 / 27.6 | element 8 |
| 16 | 43.72356 | 4.0894 | air |  |
| 17 | 146.8755 | 12.39012 | 1.532 / 48.8 | element 9 |
| 18 | -26.8478 | 3.81 | 1.755 / 27.6 | element 10 |
| 19 | -51.15052 | 0.635 | air |  |
| 20 | 66.2305 | 10.16 | 1.518 / 65.1 | element 11 |
| 21 | -61.9633 | d21 | air |  |
| 22 | infinity | 65.9638 | 1.517 / 64.2 | element 12 |
| 23 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.491 | mm | 0.092 | printed | TABLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths in inches. They are turned into mm here (1 inch = 25.4 mm).
- The object distance of 27.7 inches at position 2 is taken from surface 1; the patent does not say
  from where it counts. With it the image stays in the same plane as for a far object within 0.05
  mm.
- Correction: the front radius of element 7 is printed as 3.7041. Used here: 3.3041 inches. With it
  the focal length is 0.728 as printed (0.686 before), the image lies on the last surface at both
  object distances, the distortion at the edge is -1.9 % (the text says less than 2 %), and the
  light comes together over the whole field.
- The aperture f/2.8 is printed in the text, where it describes this lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
