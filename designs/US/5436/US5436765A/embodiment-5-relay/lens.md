# Relay lens for a head-mounted display, 8 elements, 14.619 mm

- lens: US5436765A/embodiment-5-relay
- source: US5436765A
- example: Embodiment 5 in text.md
- type: relay lens for a head-mounted display
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.619
- wavelength_um: 0.5876
- reading: AI

## Description

The relay lens of a head-mounted display by Olympus: 8 elements in two groups, a negative one toward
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
| 1 | 80.99141 | 1 | 1.7552 / 27.5 | element 1 |
| 2 | 24.92726 | 36.58627 | air |  |
| 3 | 70.69727 | 1 | 1.48749 / 70.2 | element 2 |
| 4 | 13.98134 | 1.715769 | air |  |
| 5 | 25.50551 | 1 | 1.6727 / 32.1 | element 3 |
| 6 | 16.5204 | 10.406194 | 1.744 / 44.8 | element 4 |
| 7 | -33.01851 | 7.389077 | air |  |
| 8 | 403.63217 | 1 | 1.7552 / 27.5 | element 5 |
| 9 | 20.12047 | 9.088408 | 1.48749 / 70.2 | element 6 |
| 10 | -17.91058 | 16.623492 | air |  |
| 11 | 33.65736 | 16 | 1.55232 / 63.7 | element 7 |
| 12 | -26.63178 | 1 | 1.7552 / 27.5 | element 8 |
| 13 | infinity | -0.8094738 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| F_2 | focal length of the group next to the mirror (surfaces 1 and 2) |  | -48.052 | mm | 0.192 | printed | F_2 at the head of the table of Embodiment 5 |
| F_1 | focal length of the other group (surfaces 3 and following) |  | 24.682 | mm | 0.099 | printed | F_1 at the head of the table of Embodiment 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Only the relay lens is filed. In the patent it stands tilted and shifted in front of a hollow
  mirror with two radii (-55.376 mm and -41.161 mm in embodiment 1), which throws the picture into
  the eye of the wearer. The mirror and the tilts are not drawn here.
- The light comes from the mirror side; the signs of the radii and distances are turned around,
  because in the patent the light runs to the left after the mirror.
- The patent puts the small display 5 mm behind the last surface. That is not the image of an object
  far away, because the mirror makes a picture in front of the relay.
- The table was read by an AI from the text of the patent and traced before it was taken.
