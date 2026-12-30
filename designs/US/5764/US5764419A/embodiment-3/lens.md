# Zoom projection lens, 14 elements, 106 to 214 mm

- lens: US5764419A/embodiment-3
- source: US5764419A
- example: Embodiment 3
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
- Stop: surface 14.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | d6 | d11 | d13 | d18 | Bf |
|---|---|---|---|---|---|---|
| 1 | 106 | 4.42 | 30.55 | 6.47 | 120 | 39.14 |
| 2 | 214 | 38.45 | 2.1 | 0.89 | 120 | 39.14 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.937 | 4 | 1.7618 / 26.53 | element 1 |
| 2 | 70.583 | 3.5 | air |  |
| 3 | 72.245 | 16 | 1.4875 / 70.41 | element 2 |
| 4 | 802.877 | 0.2 | air |  |
| 5 | 140.798 | 9 | 1.5891 / 61.27 | element 3 |
| 6 | -1101.478 | d6 | air |  |
| 7 | -330.513 | 2 | 1.713 / 53.83 | element 4 |
| 8 | 62.94 | 30 | air |  |
| 9 | -159.981 | 1.8 | 1.5891 / 61.27 | element 5 |
| 10 | 54.786 | 8 | 1.8052 / 25.43 | element 6 |
| 11 | 197.638 | d11 | air |  |
| 12 | -147.943 | 2 | 1.5168 / 64.17 | element 7 |
| 13 | 355.584 | d13 | air |  |
| 14 | 405.215 | 4.7 | 1.62 / 36.37 | element 8 |
| 15 | -76.981 | 0.2 | air |  |
| 16 | 45.557 | 7 | 1.5407 / 47.17 | element 9 |
| 17 | -136.173 | 3.2 | 1.8061 / 37.34 | element 10 |
| 18 | 51.08 | d18 | air |  |
| 19 | -416.624 | 14 | 1.4565 / 90.77 | element 11 |
| 20 | -102.409 | 0.2 | air |  |
| 21 | 1197.039 | 13 | 1.4565 / 90.77 | element 12 |
| 22 | -183.474 | 0.3 | air |  |
| 23 | 243.412 | 16.5 | 1.4565 / 90.77 | element 13 |
| 24 | -225.276 | 4 | 1.7618 / 26.53 | element 14 |
| 25 | -2408.505 | 10 | air |  |
| 26 | infinity | 110 | 1.5168 / 64.17 | color combining prisms and plates |
| 27 | infinity | 185 | 1.5152 / 35.29 | color combining prisms and plates |
| 28 | infinity | Bf | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 106 | mm | 0.5 | printed | table 3 |
| f_2 | focal length | position 2 | 214 | mm | 0.856 | printed | table 3 |
| image_1 | distance from the last surface to the image | position 1 | 39.14 | mm | 0.203528 | printed | table 3, Bf |
| image_2 | distance from the last surface to the image | position 2 | 39.14 | mm | 0.203528 | printed | table 3, Bf |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two corrected misprints. The index of element 10 is printed as 1.8340, as in embodiment 2, where
  1.8061 is proven. The radius of surface 22 (81 in the patent) is printed as -163.474; with
  -183.474, one digit changed, five printed numbers come out together: both focal lengths, the image
  distance 39.14 (39.23), f4/f5 = 1.182 (1.190) and D4/f45 = 0.77. As printed the focal lengths are
  98.2 and 198.3 mm and the image distance is 34.0. The Abbe number 37.34 is left as printed.
- Stop: the patent puts it at the front focus of the fourth and fifth lens groups together. From the
  table this is 2.08 mm behind surface 14.
- The table is for a screen 10 m away.
- The light runs from the screen to the picture tube in this table, against the direction in the
  projector.
- The table was read by an AI from the text of the patent and traced before it was taken.
