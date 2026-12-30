# Transfer lens of a cockpit display, 8 elements, f/1.02

- lens: US4350411A/example-1
- source: US4350411A
- example: EXAMPLE 1, in text.md
- type: relay lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 1.02
- half_field_deg: 36.5
- magnification: -2.75
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens for a head-down display in a cockpit, by Pilkington. It makes a picture of a display
tube or of a map, 2.75 times larger, on a Fresnel lens, behind which the pilot looks at it. The
scale is a focal length of 100.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 18.29 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 707.31 | 5.319 | 1.80518 / 25.43 |  |
| 2 | 124.264 | 24.095 | air |  |
| 3 | 630.258 | 32.653 | 1.69100 / 54.71 |  |
| 4 | -163.861 | 155.839 | air |  |
| 5 | 451.613 | 6.636 | 1.80518 / 25.43 |  |
| 6 | 158.646 | 51.876 | 1.51680 / 64.17 |  |
| 7 | -167.162 | 2.37 | air |  |
| 8 | 167.162 | 52.245 | 1.62041 / 60.33 |  |
| 9 | -517.39 | 7.953 | 1.62004 / 36.37 |  |
| 10 | 1129.909 | 189.598 | air |  |
| 11 | -103.884 | 7.637 | 1.51680 / 64.17 |  |
| 12 | -158.646 | 38.13 | air |  |
| 13 | -103.884 | 8.874 | 1.51680 / 64.17 |  |
| 14 | -158.646 | 149.982 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | text.md, EXAMPLE 1 |

## Printed but not compared

- The magnification of 2.75, see the notes.

## Notes

- The object distance is for the map screen. For the display tube a glass face plate stands in front
  of the lens: 9.525 mm thick, index 1.62041 / 60.33, 12.421 mm in front of surface 1.
- The last distance goes to the Fresnel lens (acrylic, 5.351 mm thick). It is not part of the table.
- The patent prints the values for a focal length of 100 and says that they can be scaled.
- The magnification is printed as 2.75. The paraxial one is 2.9: the paraxial image lies about 27 mm
  behind the Fresnel lens. The lens is so fast that the rays through the middle of the opening and
  those through its edge meet at places tens of mm apart, and the printed distance lies in the best
  focus of all of them.
- The table was read by an AI from the text of the patent and traced before it was taken.
