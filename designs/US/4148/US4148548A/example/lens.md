# Infrared zoom lens, 5 elements, 130 to 455 mm, f/2.5

- lens: US4148548A/example
- source: US4148548A
- example: Example of FIG. 1
- type: infrared telescope
- elements: 6
- surfaces: sphere
- materials: constant index
- configurations: 4
- object: infinity
- focal_length_mm: 130 to 455
- f_number: 2.5
- half_field_deg: 13.7 to 3.8
- wavelength_um: 10
- reading: AI

## Description

A zoom lens for heat radiation of 8 to 13 micrometers, by Pilkington. Two inner lenses move for
zooming. The front lens and the last two can be moved by small amounts to keep the picture sharp
when the temperature changes. A silicon window closes the cooled detector.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 10 µm. The patent names the materials only.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|---|
| 1 | 130 | 2.5 | 13.7 | 24.43 | 18.83 | 279.53 |
| 2 | 239.1 | 2.5 | not given | 46.849 | 89.259 | 186.682 |
| 3 | 350.9 | 2.5 | not given | 122.773 | 92.764 | 107.253 |
| 4 | 455 | 2.5 | 3.8 | 198.595 | 79.384 | 44.811 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 376.855 | 12.86 | 4.003 | element 1, germanium |
| 2 | 450.1 | d2 | air |  |
| 3 | 1130.012 | 8.71 | 4.003 | element 2, germanium |
| 4 | 2425.05 | d4 | air |  |
| 5 | -943.856 | 4.83 | 4.003 | element 3, germanium |
| 6 | 762.1 | d6 | air |  |
| 7 | 401.378 | 7.3 | 4.003 | element 4, germanium |
| 8 | 3126.15 | 9.755 | air |  |
| 9 | -208.236 | 6.26 | 2.4065 | element 5, zinc selenide |
| 10 | -225.856 | 200 | air |  |
| 11 | infinity | 0.45 | 3.418 | silicon window |
| 12 | infinity | 26.62 | air |  |

Materials are indexes at 10 µm: 4.003 for germanium, 2.4065 for zinc selenide and 3.418 for silicon.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 130 | mm | 0.52 | printed | table of the focal lengths |
| f_2 | focal length | position 2 | 239.1 | mm | 0.9564 | printed | table of the focal lengths |
| f_3 | focal length | position 3 | 350.9 | mm | 1.4036 | printed | table of the focal lengths |
| f_4 | focal length | position 4 | 455 | mm | 1.82 | printed | table of the focal lengths |
| bf_1 | distance from the last surface to the image | position 1 | 26.62 | mm | 0.45 | printed | table of the lens |
| bf_2 | distance from the last surface to the image | position 2 | 26.62 | mm | 0.45 | printed | table of the lens |
| bf_3 | distance from the last surface to the image | position 3 | 26.62 | mm | 0.45 | printed | table of the lens |
| bf_4 | distance from the last surface to the image | position 4 | 26.62 | mm | 0.45 | printed | table of the lens |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names germanium, zinc selenide and silicon without indexes. With the usual indexes at
  10 µm all four printed focal lengths follow within 0.15 %, and the image distance stays the same
  within 0.04 mm, 0.4 mm from the printed one. The patent sets the distance in front of the window
  by focusing (200.0 mm "nominal").
- The picture surface is curved, with a radius of -165 mm.
- Field: the printed 27.4 to 7.6 degrees are the full field.
- The table was read by an AI from the text of the patent and traced before it was taken.
