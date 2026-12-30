# Relay lens for a head-mounted display, 6 elements, 15.58 mm

- lens: US5436765A/embodiment-4-relay
- source: US5436765A
- example: Embodiment 4 in text.md
- type: relay lens for a head-mounted display
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.58
- wavelength_um: 0.5876
- reading: AI

## Description

The relay lens of a head-mounted display by Olympus: 6 elements in two groups, a negative one toward
the mirror and a positive one toward the display. In use a hollow mirror in front of the eye shows
the picture of the display enlarged.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.528 | 1 | 1.56873 / 63.1 | element 1 |
| 2 | 11.30946 | 11.925756 | air |  |
| 3 | 42.63346 | 12.8883 | 1.6727 / 32.1 | element 2 |
| 4 | -36.42143 | 0.1 | air |  |
| 5 | 242.44093 | 1 | 1.7552 / 27.5 | element 3 |
| 6 | 16.63655 | 8.515946 | 1.50378 / 66.8 | element 4 |
| 7 | -13.87577 | 16.623492 | air |  |
| 8 | 38.60163 | 18.327962 | 1.641 / 56.9 | element 5 |
| 9 | -26.22947 | 1 | 1.80518 / 25.4 | element 6 |
| 10 | 204.53911 | -0.8376425 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| F_2 | focal length of the group next to the mirror (surfaces 1 and 2) |  | -26.741 | mm | 0.107 | printed | F_2 at the head of the table of Embodiment 4 |
| F_1 | focal length of the other group (surfaces 3 and following) |  | 18.727 | mm | 0.075 | printed | F_1 at the head of the table of Embodiment 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Only the relay lens is filed. In the patent it stands tilted and shifted in front of a hollow
  mirror with two radii (-55.376 mm and -41.161 mm in embodiment 1), which throws the picture into
  the eye of the wearer. The mirror and the tilts are not drawn here.
- The light comes from the mirror side; the signs of the radii and distances are turned around,
  because in the patent the light runs to the left after the mirror.
- The patent puts the small display 6.25481 mm behind the last surface. That is not the image of an
  object far away, because the mirror makes a picture in front of the relay.
- The table was read by an AI from the text of the patent and traced before it was taken.
