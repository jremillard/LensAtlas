# Projector for a small display inside an operating microscope, by Olympus

- lens: US6088154A/projecting-system-1
- source: US6088154A
- example: Image projecting optical system, FIG. 13, in text.md
- type: microscope relay lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

From the patent "Operating microscope" by Olympus. A small liquid crystal display is projected into
the eyepiece of an operating microscope, so that the surgeon sees an electronic picture beside the
magnified one. The first group makes the light parallel, the second focuses it behind a prism.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 36.5711 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | d7 |
|---|---|
| 1 | 6 |
| 2 | 21.5536 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.0398 | 2.1 | 1.76182/26.52 |  |
| 2 | 29.4024 | 4.5 | 1.51633/64.14 |  |
| 3 | -40.1071 | 2 | air |  |
| 4 | 492.0841 | 2.5 | 1.51742/52.43 |  |
| 5 | -51.2531 | 15 | air |  |
| 6 | infinity | 12 | 1.56883/56.36 | prism |
| 7 | infinity | d7 | air |  |
| 8 | infinity | 11 | 1.56883/56.36 | prism |
| 9 | infinity | 2.4 | air |  |
| 10 | 14.2721 | 4 | 1.51742/52.43 |  |
| 11 | -8.0096 | 1.1 | 1.76182/26.52 |  |
| 12 | -16.512 | 8.5 | air |  |
| 13 | infinity | 14 | 1.56883/56.36 | prism |
| 14 | infinity | 0.5 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | distance from the last surface to the paraxial image | position 1 | 0.5 | mm | 0.1 | printed | last distance of the table |
| image_2 | distance from the last surface to the paraxial image | position 2 | 0.5 | mm | 0.1 | printed | last distance of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space behind surface 7 changes when the two eyepieces are set to the distance of the eyes. The
  light is parallel there, so the picture stays in place. The patent prints the smallest and the
  largest value.
- The table was read by an AI from the text of the patent and traced before it was taken.
