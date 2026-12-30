# Zoom lens for an underwater camera, 9 elements, 20.6 to 34 mm, f/2.88

- lens: US5490012A/table-1
- source: US5490012A
- example: Table 1 in text.md
- type: zoom lens, underwater
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.6007 to 34.0012
- f_number: 2.88
- half_field_deg: 39.9 to 25.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens, underwater by Nikon Corporation from the patent "Underwater wide angle zoom lens". It
has 9 elements with spherical surfaces only. The focal length is 20.6007 to 34.0012 mm at f/2.88,
with a half field of 39.9 to 25.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 20.6007 | 2.88 | 39.9 | 7.9672 | 34.1678 | 1.1021 | 38.563 |
| 2 | 26.5009 | 2.88 | not given | 18.9022 | 17.6102 | 6.7247 | 38.563 |
| 3 | 34.0012 | 2.88 | 25.7 | 24.4123 | 4.9839 | 13.8409 | 38.563 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | 1.33306 / 54 | water |
| 2 | 111.6 | 20 | 1.5168 / 64.1 | element 1 |
| 3 | 255.08 | d3 | air |  |
| 4 | 60.23 | 3 | 1.79668 / 45.4 | element 2 |
| 5 | 26.23 | 15 | air |  |
| 6 | 2180.836 | 2 | 1.77279 / 49.4 | element 3 |
| 7 | 38.846 | 7 | air |  |
| 8 | 40.565 | 5.6 | 1.71736 / 29.5 | element 4 |
| 9 | 100.316 | d9 | air |  |
| 10 | 49.471 | 6 | 1.66755 / 42 | element 5 |
| 11 | -69.274 | 2.2 | air |  |
| 12 | 29.429 | 5.5 | 1.62041 / 60.2 | element 6 |
| 13 | 70.582 | 2 | air |  |
| 14 | -35.2 | 7 | 1.80518 / 25.4 | element 7 |
| 15 | 37.948 | 1.7 | air |  |
| 16 | -85.856 | 4 | 1.6968 / 55.6 | element 8 |
| 17 | -37.179 | 0.4 | air |  |
| 18 | 327.07 | 4.3 | 1.7481 / 52.3 | element 9 |
| 19 | -33.237 | d19 | air |  |
| 20 | infinity | 1.3 | 1.5168 / 64.1 | plate |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6007 | mm | 0.0824 | printed | Table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.563 | mm | 0.02 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 26.5009 | mm | 0.106 | printed | Table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 38.563 | mm | 0.02 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 34.0012 | mm | 0.136 | printed | Table 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 38.563 | mm | 0.02 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the aperture stop between the two positive lenses at the front of the third group,
  surfaces 11 and 12, and does not print its distance. A second, fixed stop stands in front of the
  third group.
- Surface 1 is not a part of the lens: it is a plane with water behind it, because the object lies
  in water. The surfaces of the patent begin at 2 here.
- The printed focal length is the one on the picture side with water in front.
- The printed field angle is measured in the water. In air in front of surface 1 it corresponds to a
  larger angle (sine times 1.333).
- Four radii have lost their first digits in the text (surfaces 9, 12, 13 and 15: "0.316", "9.429",
  "0.582", "7.948"). They were found from other printed numbers: 100.316 from the focal length of
  group 2, 37.948 from the ratio r3e/r3f of table 4, 29.429 and 70.582 from the three focal lengths
  and image distances. All six printed values then come out in five digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
