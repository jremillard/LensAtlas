# Telescope of night-vision goggles for both eyes

- lens: US4392710A/example-3-telescope
- source: US4392710A
- example: Example 3, surfaces R8 to R15
- type: telescope
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

One of the two small telescopes of night-vision goggles with a single image tube. It looks at the
virtual image made by the mirror magnifier and turns the picture upright, so that the image tube
needs no inverting stage. Two flat mirrors between objective and eyepiece bring the beam to the eye;
they are not listed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 251.6 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 9.6 mm
  for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves as from an object 399.6 mm away.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 155.803 | 2.35 | 1.51680 / 64.17 |  |
| 2 | -155.803 | 16 | air |  |
| 3 | 55.724 | 2.9 | 1.78472 / 25.75 |  |
| 4 | -55.724 | 53.768 | air |  |
| 5 | -155.803 | 4.2 | 1.68900 / 49.47 |  |
| 6 | -29.31 | 0.5 | air |  |
| 7 | 55.724 | 3.6 | 1.68900 / 49.47 |  |
| 8 | -155.803 |  | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance of the final virtual image from the last surface | ray that goes through the edge of the exit pupil, 3.5 mm from the axis | -399.6 | mm | 45 | printed | text, paragraph 23 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: the magnifier (example-3-collimator) puts its image 249.6 mm in front of its last
  surface, and the telescope follows 2.0 mm behind it.
- Aperture: the text prints an exit pupil of 7.0 mm diameter, 29.5 mm behind the last surface. The
  entrance pupil for drawings is chosen so that the rays fill it.
- The image distance changes strongly with the height of the ray (spherical aberration): 262 mm near
  the axis, 361 mm at the edge of the exit pupil, 400 mm for a ray that crosses the pupil 4 mm from
  the axis. So the printed value has a wide tolerance.
- The table was read by an AI from the text of the patent and traced before it was taken.
