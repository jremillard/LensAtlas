# Conversion lens between a microscope for near images and a tube for parallel light

- lens: US6208462B1/embodiment
- source: US6208462B1
- example: Embodiment, FIG. 4, in text.md
- type: microscope relay lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Three elements by Olympus that are put into an inverted microscope. Its lenses form an image at a
fixed place. This group makes the light parallel again before the image, so that observation tubes
made for parallel light can be used.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object: at 179.5846 behind surface 1, a virtual one.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it.
- Field: not given in the text.
- No image: the light leaves the group nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -205.0413 | 5.0033 | 1.60562/43.7 | r11 in the patent |
| 2 | -54.8436 | 3.9953 | 1.48749/70.23 | r12 in the patent |
| 3 | 46.0404 | 11.2511 | air | r13 in the patent |
| 4 | 53.1927 | 5.0024 | 1.60311/60.64 | r14 in the patent |
| 5 | 103.063 | 100 | air | r15 in the patent |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| pupil | image of the pupil that lies 28.0090 mm in front of surface 4, behind the last surface | surfaces 4 and 5 only | -35.0939 | mm | 0.002 | printed | text.md: 35.0939 mm on the specimen side of r15 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated: the light leaves with its image 4.7 m away, "nearly infinite" as the text says.
- The last thickness is only a place to look at the light.
- The table was read by an AI from the text of the patent and traced before it was taken.
