# Zoom projection lens, 14 elements, 106 to 214 mm

- lens: US5764419A/embodiment-2
- source: US5764419A
- example: Embodiment 2
- type: zoom projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 106 to 214
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

Zoom lens for a projector with three pictures in red, green and blue, by Nikon. Behind the lens
stand long glass blocks that join the three colors. The light meets the pictures nearly at right
angles (telecentric), so all three keep the same size and color. The second and third groups move,
the other three stand still.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 10000 from surface 1.
- Stop: surface 13.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | d5 | d10 | d12 | d17 | Bf |
|---|---|---|---|---|---|---|
| 1 | 106 | 3.82 | 34.14 | 7.54 | 110 | 21.8 |
| 2 | 214 | 43.31 | 1.96 | 0.23 | 110 | 21.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 287.387 | 4 | 1.699 / 30.07 | element 1 |
| 2 | 110.676 | 12.5 | 1.4875 / 70.41 | element 2 |
| 3 | -459.845 | 0.2 | air |  |
| 4 | 89.755 | 11 | 1.5168 / 64.17 | element 3 |
| 5 | 487.576 | d5 | air |  |
| 6 | 147.927 | 2.6 | 1.713 / 53.83 | element 4 |
| 7 | 50.321 | 30 | air |  |
| 8 | -71.063 | 1.8 | 1.5891 / 61.27 | element 5 |
| 9 | 49.941 | 8 | 1.6889 / 31.18 | element 6 |
| 10 | -971.484 | d10 | air |  |
| 11 | -128.515 | 2 | 1.4875 / 70.41 | element 7 |
| 12 | 458.497 | d12 | air |  |
| 13 | 232.338 | 5 | 1.6477 / 33.85 | element 8 |
| 14 | -120.304 | 0.2 | air |  |
| 15 | 33.945 | 7 | 1.5407 / 47.17 | element 9 |
| 16 | -377.44 | 3.2 | 1.8061 / 37.34 | element 10 |
| 17 | 36.901 | d17 | air |  |
| 18 | 2477.855 | 17 | 1.4565 / 90.77 | element 11 |
| 19 | -122.231 | 0.2 | air |  |
| 20 | 413.36 | 17 | 1.4565 / 90.77 | element 12 |
| 21 | -171.183 | 0.3 | air |  |
| 22 | 248.42 | 15.5 | 1.4565 / 90.77 | element 13 |
| 23 | -248.42 | 1.5 | air |  |
| 24 | -204.221 | 4 | 1.7283 / 28.41 | element 14 |
| 25 | 5491.288 | 5 | air |  |
| 26 | infinity | 110 | 1.5168 / 64.17 | color combining prisms and plates |
| 27 | infinity | 185 | 1.5152 / 35.29 | color combining prisms and plates |
| 28 | infinity | Bf | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 106 | mm | 0.5 | printed | table 2 |
| f_2 | focal length | position 2 | 214 | mm | 0.856 | printed | table 2 |
| image_1 | distance from the last surface to the image | position 1 | 21.8 | mm | 0.11336 | printed | table 2, Bf |
| image_2 | distance from the last surface to the image | position 2 | 21.8 | mm | 0.11336 | printed | table 2, Bf |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Corrected misprint: the index of element 10 is printed as 1.8340. With 1.8061, the index of this
  element in embodiments 1, 4, 5 and 6, four printed numbers come out together: both focal lengths,
  the image distance 21.80 (21.87; as printed 37.4), f4/f5 = 1.56 (1.57; as printed 1.84) and D4/f45
  = 0.74. The Abbe number 37.34 is left as printed.
- Stop: the patent puts it at the front focus of the fourth and fifth lens groups together. From the
  table this is 1.55 mm behind surface 13.
- The table is for a screen 10 m away.
- The light runs from the screen to the picture tube in this table, against the direction in the
  projector.
- The table was read by an AI from the text of the patent and traced before it was taken.
