# Zoom lens for an underwater camera, 11 elements, 20.6 to 34 mm, f/2.88

- lens: US5490012A/table-2
- source: US5490012A
- example: Table 2 in text.md
- type: zoom lens, underwater
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.6 to 34.0001
- f_number: 2.88
- half_field_deg: 40.3 to 25.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens, underwater by Nikon Corporation from the patent "Underwater wide angle zoom lens". It
has 11 elements with spherical surfaces only. The focal length is 20.6 to 34.0001 mm at f/2.88, with
a half field of 40.3 to 25.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d11 | d22 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 20.6 | 2.88 | 40.3 | 7.2426 | 32.2119 | 1 | 38.75 |
| 2 | 26.5 | 2.88 | not given | 18.5556 | 14.6886 | 7.2103 | 38.75 |
| 3 | 34.0001 | 2.88 | 25.9 | 23.4851 | 2.1326 | 14.8367 | 38.75 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | 1.33306 / 54 | water |
| 2 | 120 | 12 | 1.5168 / 64.1 | element 1 |
| 3 | 126.649 | d3 | air |  |
| 4 | 61.371 | 2 | 1.84042 / 43.3 | element 2 |
| 5 | 31.549 | 13.6 | air |  |
| 6 | 484.524 | 6.4 | 1.72 / 50.3 | element 3 |
| 7 | -92.177 | 0.4 | air |  |
| 8 | -110.435 | 2 | 1.77279 / 49.4 | element 4 |
| 9 | 32.589 | 6.8 | air |  |
| 10 | 37.334 | 5.4 | 1.72825 / 28.3 | element 5 |
| 11 | 88.215 | d11 | air |  |
| 12 | 42.284 | 5 | 1.744 / 45.1 | element 6 |
| 13 | -37.228 | 1 | 1.90265 / 35.8 | element 7 |
| 14 | -70.505 | 2.2 | air |  |
| 15 | 36.904 | 6 | 1.72825 / 28.3 | element 8 |
| 16 | 64.592 | 2.1 | air |  |
| 17 | -30.514 | 7 | 1.86074 / 23 | element 9 |
| 18 | 45.292 | 1.4 | air |  |
| 19 | -105.278 | 4.2 | 1.717 / 48.1 | element 10 |
| 20 | -33.503 | 0.3 | air |  |
| 21 | 540.66 | 4.2 | 1.77279 / 49.4 | element 11 |
| 22 | -34.405 | d22 | air |  |
| 23 | infinity | 1 | 1.5168 / 64.1 | plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | Table 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.75 | mm | 0.02 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 26.5 | mm | 0.106 | printed | Table 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 38.75 | mm | 0.02 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 34.0001 | mm | 0.136 | printed | Table 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 38.75 | mm | 0.02 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the aperture stop between the two positive lenses (one of them cemented) at the
  front of the third group, surfaces 14 and 15, and does not print its distance. A second, fixed
  stop stands in front of the third group.
- Surface 1 is not a part of the lens: it is a plane with water behind it, because the object lies
  in water. The surfaces of the patent begin at 2 here.
- The printed focal length is the one on the picture side with water in front.
- The printed field angle is measured in the water. In air in front of surface 1 it corresponds to a
  larger angle (sine times 1.333).
- Two radii have lost their first digits in the text (surfaces 9 and 11: "2.589", "8.215"). Used
  here: 32.589 and 88.215. They follow from the focal length of group 2, and with them the three
  focal lengths and image distances come out in five digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
