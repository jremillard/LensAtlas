# Camera finder seen from above, objective and roof prism

- lens: US4957356A/fig-5-waist-level
- source: US4957356A
- example: Numerical Example (FIG. 5), Waist-Level Part
- type: viewfinder
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

The upper finder of a camera that has two. The photographer holds the camera at the waist and looks
down on a small ground glass. A lens and a roof prism with a curved front form the picture on the
top face of the prism, which has fine rings (Fresnel). By Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is probably at the d line (587.6 nm). The patent does not say.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1916 | 11.5 | 1.50137 |  |
| 2 | -16.65 | 0.5 | air |  |
| 3 | 34.73 | 31 | 1.50137 | roof prism |

Materials are the index. The patent prints no Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance from surface 3 to the picture in the glass | object far away | 31 | mm | 3 | printed | D 5 of the table, the ground top face |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The picture lies in the glass on the top face of the prism. For rays near the axis it is 33.6 mm
  behind surface 3, for rays 5 mm from the axis 31.0 mm.
- The roof prism turns the light up by 90 degrees. The table here is unfolded.
- The prism thickness is printed as D 5, the third in the list. It is taken as D 3.
- The power of the Fresnel rings is not printed. They only guide light to the eye.
- Left out: the waist-level part of FIG. 4. With its table the picture lies 33.6 mm behind the front
  of the prism, and the prism is 23.20 mm long. Either this length should be 33.20 or a radius has a
  wrong sign; the text does not show which.
- The table was read by an AI from the text of the patent and traced before it was taken.
