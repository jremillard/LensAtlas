# Studio camera lens, narrow angle, 10 elements, 55.474 mm, f/2.8

- lens: US4249805A/table-1
- source: US4249805A
- example: TABLE 1, foreground lens, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 55.474
- f_number: 2.8
- half_field_deg: 10.89
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens to put two scenes together into one picture, by Magicam. This one films the actors in
front (narrow angle, for television); a second camera with another lens films a small model as the
background, and both turn together. So that the two pictures stay in register, the entrance pupil
stands still while the lens is focused, and the size of the picture hardly changes. The last element
is the beam splitter of the camera.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.89 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d11 | d16 | d18 |
|---|---|---|---|---|
| 1 | infinity | 32.73552 | 0.508 | 24.19604 |
| 2 | 635 | 28.067 | 1.0922 | 28.2575 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6192.02724 | 7.62 | 1.487 / 70.4 | element 1 |
| 2 | 196.62394 | 13.30706 | air |  |
| 3 | -52.58308 | 5.842 | 1.785 / 26.1 | element 2 |
| 4 | 1018.83972 | 8.73252 | air |  |
| 5 | -162.5092 | 12.52982 | 1.750 / 35.0 | element 3 |
| 6 | -55.47614 | 0.508 | air |  |
| 7 | 63.58382 | 15.748 | 1.682 / 48.2 | element 4 |
| 8 | 693.12282 | 21.6408 | air |  |
| 9 | 53.89626 | 10.668 | 1.517 / 64.2 | element 5 |
| 10 | 25.16632 | 64.28232 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 143.75892 | 8.255 | 1.755 / 27.6 | element 6 |
| 13 | 49.07026 | 5.02412 | air |  |
| 14 | -270.16202 | 9.95426 | 1.517 / 52.2 | element 7 |
| 15 | -23.59914 | 3.81 | 1.699 / 30.1 | element 8 |
| 16 | -44.54398 | d16 | air |  |
| 17 | 99.822 | 8.89 | 1.613 / 57.4 | element 9 |
| 18 | -55.83936 | d18 | air |  |
| 19 | infinity | 65.786 | 1.517 / 64.2 | element 10 |
| 20 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 55.474 | mm | 0.277 | printed | TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths in inches. They are turned into mm here (1 inch = 25.4 mm).
- The object distance of 25 inches at position 2 is taken from surface 1; the patent does not say
  from where it counts. With it the image stays in the same plane as for a far object within 0.05
  mm.
- The table prints the index of element 5 one line too low.
- The aperture f/2.8 is printed in the text, where it describes this lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
