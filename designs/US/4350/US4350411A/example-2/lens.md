# Transfer lens of a cockpit display, 7 elements, f/0.99

- lens: US4350411A/example-2
- source: US4350411A
- example: EXAMPLE 2, in text.md
- type: relay lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 0.99
- half_field_deg: 36.0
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

- Object at a distance of 13.747 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1181.789 | 4.673 | 1.78472 / 25.76 |  |
| 2 | 140.179 | 29.17 | air |  |
| 3 | 863.839 | 30.167 | 1.71300 / 53.93 |  |
| 4 | -174.308 | 156.665 | air |  |
| 5 | 454.175 | 6.275 | 1.78472 / 25.76 |  |
| 6 | 129.746 | 62.697 | 1.58913 / 61.27 |  |
| 7 | -254.457 | 0.919 | air |  |
| 8 | 178.588 | 46.682 | 1.58913 / 61.27 |  |
| 9 | -751.714 | 186.082 | air | R10 of the patent |
| 10 | -99.114 | 8.48 | 1.58913 / 61.27 | R11 of the patent |
| 11 | -150.049 | 33.213 | air | R12 of the patent |
| 12 | -99.114 | 9.452 | 1.58913 / 61.27 | R13 of the patent |
| 13 | -150.049 | 161.059 | air | R14 of the patent |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | text.md, EXAMPLE 2 |

## Printed but not compared

- The magnification of 2.75, see the notes.

## Notes

- The object distance is for the map screen. For the display tube a glass face plate stands in front
  of the lens: 9.846 mm thick, index 1.62041 / 60.33, 7.68 mm in front of surface 1.
- The last distance goes to the Fresnel lens (acrylic, 5.335 mm thick). It is not part of the table.
- The patent prints the values for a focal length of 100 and says that they can be scaled.
- The magnification is printed as 2.75. The paraxial one is 2.9: the paraxial image lies about 27 mm
  behind the Fresnel lens. The lens is so fast that the rays through the middle of the opening and
  those through its edge meet at places tens of mm apart, and the printed distance lies in the best
  focus of all of them.
- The table was read by an AI from the text of the patent and traced before it was taken.
