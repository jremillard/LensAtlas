# Eyepiece for night vision goggles, 5 elements, 27.05 mm

- lens: US7154683B1/example-1
- source: US7154683B1
- example: TABLES I and II, Example 1, in text.md
- type: eyepiece
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.05
- half_field_deg: 19.85
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for looking at the screen of an image intensifier. Four of its five lenses are the same.
The distance to the screen is 10.58 mm. Example 2 has the same lenses with other spaces and more
room in front of the screen. The table runs from the eye to the screen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 14.
- Half field: 19.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 29 | air | stop, pupil of the eye |
| 2 | 38.835 | 4.05 | 1.788 / 47.4 | element 1, eye lens |
| 3 | infinity | 2.856 | air |  |
| 4 | 38.835 | 4.05 | 1.788 / 47.4 | element 2 |
| 5 | infinity | 2.151 | air |  |
| 6 | -78.466 | 1.785 | 1.923 / 18.9 | element 3 |
| 7 | 41.7068 | 4.54 | air |  |
| 8 | 38.835 | 4.05 | 1.788 / 47.4 | element 4 |
| 9 | infinity | 3.511 | air |  |
| 10 | 38.835 | 4.05 | 1.788 / 47.4 | element 5 |
| 11 | infinity | 10.58 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.05 | mm | 0.108 | printed | TABLE II in text.md |
| bf | paraxial focus from the last surface |  | 10.58 | mm | 0.02 | printed | TABLE II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the lenses from the screen to the eye. The order is turned round here, so that
  light enters from the eye.
- Which side of the negative lens faces the screen: table I lists the radius 78.466 mm in front and
  41.7068 mm at the back, but three claims (12, 13 and 14) say "a front concave surface with a radius
  of 41.7068 mm, a rear concave surface with a radius of 78.466 mm". The claims are right: with them
  the light of the edge of the field comes together much better, and in example 1 the calculated
  distance to the screen is 10.588 mm for the printed 10.58 mm. With the table it is 10.85 mm.
- The four positive lenses have their flat side in front, towards the screen (claim 11). The minus
  signs of table I are not used: the text calls the negative lens biconcave.
- The printed distance to the screen, 10.58 mm, agrees with the calculated one within 0.01 mm.
- The screen is 18 mm wide.
- The glasses are Ohara S-LAH64 and S-NPH2.
- The table was read by an AI from the text of the patent and traced before it was taken.
