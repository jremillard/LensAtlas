# Relay lens for a head-mounted display, 3 elements, 16.667 mm

- lens: US5436765A/embodiment-7-relay
- source: US5436765A
- example: Embodiment 7 in text.md
- type: relay lens for a head-mounted display
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.667
- wavelength_um: 0.5876
- reading: AI

## Description

The relay lens of a head-mounted display by Olympus: 3 elements in two groups, a negative one toward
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
| 1 | 13.57224 | 1 | 1.618 / 63.4 | element 1 |
| 2 | 8.43996 | 23.230568 | air |  |
| 3 | 24.49654 | 1 | 1.80518 / 25.4 | element 2 |
| 4 | 8.57513 | 5.797191 | 1.66989 / 51.1 | element 3 |
| 5 | -17.69302 | 25.80214 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| F_2 | focal length of the group next to the mirror (surfaces 1 and 2) |  | -39.019 | mm | 0.156 | printed | F_2 at the head of the table of Embodiment 7 |
| F_1 | focal length of the other group (surfaces 3 and following) |  | 19.133 | mm | 0.077 | printed | F_1 at the head of the table of Embodiment 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Only the relay lens is filed. In the patent it stands tilted and shifted in front of a hollow
  mirror with two radii (-55.376 mm and -41.161 mm in embodiment 1), which throws the picture into
  the eye of the wearer. The mirror and the tilts are not drawn here.
- The light comes from the mirror side; the signs of the radii and distances are turned around,
  because in the patent the light runs to the left after the mirror.
- The patent puts the small display 34.9598 mm behind the last surface. That is not the image of an
  object far away, because the mirror makes a picture in front of the relay.
- The table was read by an AI from the text of the patent and traced before it was taken.
