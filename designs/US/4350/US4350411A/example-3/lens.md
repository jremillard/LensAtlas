# Transfer lens of a cockpit display, 10 elements, f/0.84

- lens: US4350411A/example-3
- source: US4350411A
- example: EXAMPLE 3, in text.md
- type: relay lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 0.84
- half_field_deg: 37.0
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

- Object at a distance of 13.84 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -905.791 | 4.83 | 1.78470 / 26.08 |  |
| 2 | 168.061 | 24.071 | air |  |
| 3 | 1054.997 | 38.629 | 1.71700 / 47.98 |  |
| 4 | -156.684 | 153.448 | air |  |
| 5 | 868.056 | 5.154 | 1.78470 / 26.08 |  |
| 6 | 227.555 | 58.671 | 1.62041 / 60.33 |  |
| 7 | -227.555 | 0.685 | air |  |
| 8 | 252.369 | 6.196 | 1.78470 / 26.08 |  |
| 9 | 132.8 | 55.381 | 1.51680 / 64.17 |  |
| 10 | 713.657 | 0.685 | air |  |
| 11 | 135.484 | 40.165 | 1.71700 / 47.98 | R15 of the patent |
| 12 | 258.938 | 90.166 | air | R16 of the patent |
| 13 | 258.938 | 14.476 | 1.78470 / 26.08 | R17 of the patent |
| 14 | 512.981 | 52.894 | air | R18 of the patent |
| 15 | -97.355 | 6.58 | 1.60562 / 43.93 | R11 of the patent |
| 16 | -158.573 | 31.748 | air | R12 of the patent |
| 17 | -97.355 | 7.293 | 1.60562 / 43.93 | R13 of the patent |
| 18 | -158.573 | 177.498 | air | R14 of the patent |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | text.md, EXAMPLE 3 |

## Printed but not compared

- The magnification of 2.75, see the notes.

## Notes

- The object distance is for the map screen. For the display tube a glass face plate stands in front
  of the lens: 10.281 mm thick, index 1.62041 / 60.33, 7.505 mm in front of surface 1.
- The last distance goes to the Fresnel lens (acrylic, 5.571 mm thick). It is not part of the table.
- The patent prints the values for a focal length of 100 and says that they can be scaled.
- The magnification is printed as 2.75. The paraxial one is 2.9: the paraxial image lies about 27 mm
  behind the Fresnel lens. The lens is so fast that the rays through the middle of the opening and
  those through its edge meet at places tens of mm apart, and the printed distance lies in the best
  focus of all of them.
- The table was read by an AI from the text of the patent and traced before it was taken.
