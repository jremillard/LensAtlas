# Mirror magnifier of night-vision goggles for both eyes

- lens: US4392710A/example-3-collimator
- source: US4392710A
- example: Example 3, surfaces R1 to R7
- type: eyepiece
- elements: 5
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The front part of night-vision goggles with one image tube for two eyes. A thick meniscus whose
faces are partly mirrored works as a solid Cassegrain system: the light enters through a cemented
concave lens in the middle, goes back and forth between the mirrors and leaves around the central
mirror. A weak lens corrects the color. Two small telescopes, one for each eye, look at the enlarged
picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 0.59 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/3 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves as from an object 249.6 mm away.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -155.803 | 8.17 | 1.60738 / 56.65 |  |
| 2 | sphere | 36.919 | 11.46 | 1.60738 / 56.65 | cemented face; its outer part is the mirror R4 |
| 3 | sphere | 32.446 | -11.46 | mirror | central mirror |
| 4 | sphere | 36.919 | 11.46 | mirror | outer mirror |
| 5 | sphere | 32.446 | 7.2 | air |  |
| 6 | sphere | -95.01 | 3.3 | 1.78472 / 25.75 |  |
| 7 | sphere | -63.027 | 2 | air |  |
| 8 | sphere | infinity |  |  | plane of the first surface of the telescopes, not an image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance of the virtual image from the last surface | object 0.59 mm in front of surface 1; rays of the used ring, which leave the object at 0.2 to 0.4 rad | -249.6 | mm | 3 | printed | text, paragraph 23 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The meniscus is passed three times: surface 2 (the cemented middle) and surface 4 (its mirrored
  outer part) are the same face, and so are surface 3 (central mirror) and surface 5 (the clear
  outer part).
- The central mirror blocks the middle of the beam. The two telescopes stand beside the axis and use
  only parts of the ring. The telescope of this example is example-3-telescope.
- The table was read by an AI from the text of the patent and traced before it was taken.
