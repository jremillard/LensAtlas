# Zoom projection lens, 14 elements, 105.99 to 213.942 mm

- lens: US5764419A/embodiment-5
- source: US5764419A
- example: Embodiment 5
- type: zoom projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 105.99 to 213.942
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
| 1 | 105.99 | 3.425 | 40.919 | 3.303 | 112.32 | 43.291 |
| 2 | 213.942 | 42.937 | 2.778 | 1.933 | 112.32 | 43.291 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 202.60379 | 4 | 1.80518 / 25.44 | element 1 |
| 2 | 114.599 | 12.5 | 1.5168 / 64.11 | element 2 |
| 3 | -1845.3439 | 0.2 | air |  |
| 4 | 101.18169 | 11 | 1.5168 / 64.11 | element 3 |
| 5 | 1191.4361 | d5 | air |  |
| 6 | 358.77826 | 3 | 1.7725 / 49.64 | element 4 |
| 7 | 59.05219 | 30 | air |  |
| 8 | -76.08195 | 3 | 1.58913 / 61.17 | element 5 |
| 9 | 83.466 | 7 | 1.80518 / 25.44 | element 6 |
| 10 | -16332.897 | d10 | air |  |
| 11 | -139.62543 | 2 | 1.5168 / 64.11 | element 7 |
| 12 | 466.1772 | d12 | air |  |
| 13 | 215.18027 | 5 | 1.64769 / 33.83 | element 8 |
| 14 | -110.33308 | 0.2 | air |  |
| 15 | 40.68994 | 7 | 1.54072 / 47.22 | element 9 |
| 16 | -290.06 | 3.2 | 1.8061 / 40.93 | element 10 |
| 17 | 44.49188 | d17 | air |  |
| 18 | -297.78101 | 10 | 1.497 / 81.60 | element 11 |
| 19 | -158.05425 | 0.2 | air |  |
| 20 | 388.02374 | 15.5 | 1.497 / 81.60 | element 12 |
| 21 | -191.90229 | 0.3 | air |  |
| 22 | 328.06121 | 4 | 1.74 / 28.26 | element 13 |
| 23 | 122.20393 | 24 | 1.497 / 81.60 | element 14 |
| 24 | -282.90605 | 10 | air |  |
| 25 | infinity | 110 | 1.5168 / 64.11 | color combining prisms and plates |
| 26 | infinity | 185 | 1.5152 / 35.29 | color combining prisms and plates |
| 27 | infinity | Bf | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 105.99 | mm | 0.5 | printed | table 5 |
| f_2 | focal length | position 2 | 213.942 | mm | 0.855768 | printed | table 5 |
| image_1 | distance from the last surface to the image | position 1 | 43.291 | mm | 0.2251132 | printed | table 5, Bf |
| image_2 | distance from the last surface to the image | position 2 | 43.291 | mm | 0.2251132 | printed | table 5, Bf |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 18 is damaged in the text ("-297.78i01"); -297.78101 is taken. The radius of
  surface 3 is printed as -1845.3439, in embodiments 4 and 6 as -1845.3489; the difference has no
  effect.
- Stop: the patent puts it at the front focus of the fourth and fifth lens groups together. From the
  table this is 0.11 mm in front of surface 13.
- The table is for a screen 10 m away.
- The light runs from the screen to the picture tube in this table, against the direction in the
  projector.
- The table was read by an AI from the text of the patent and traced before it was taken.
