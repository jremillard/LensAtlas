# Projector for a small display inside an operating microscope, by Olympus

- lens: US6088154A/projecting-system-2
- source: US6088154A
- example: Image projecting optical system, FIG. 14, in text.md
- type: microscope relay lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

From the patent "Operating microscope" by Olympus. A small liquid crystal display is projected into
the eyepiece of an operating microscope, so that the surgeon sees an electronic picture beside the
magnified one. The first group makes the light parallel, the second focuses it behind a prism. This
version is for displays with more pixels.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 36.5 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | d6 |
|---|---|
| 1 | 36.5 |
| 2 | 52.05635 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.1074 | 2.8 | 1.81600/46.62 |  |
| 2 | -112.1074 | 3.1 | air |  |
| 3 | -129.102 | 2.2 | 1.84666/23.78 |  |
| 4 | 129.102 | 3.1 | air |  |
| 5 | 72.0703 | 3.2 | 1.81600/46.62 |  |
| 6 | -72.0703 | d6 | air |  |
| 7 | 39.0847 | 2.2 | 1.88300/40.76 |  |
| 8 | -19.1041 | 1.2 | air |  |
| 9 | -12.4648 | 1.2 | 1.72151/29.23 |  |
| 10 | 12.4648 | 1.2 | air |  |
| 11 | 15.7439 | 2.7 | 1.88300/40.76 |  |
| 12 | -25.2987 | 8.97 | air |  |
| 13 | infinity | 14 | 1.56883/56.36 | prism |
| 14 | infinity | 0.7667 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | distance from the last surface to the paraxial image | position 1 | 0.7667 | mm | 0.1 | printed | last distance of the table |
| image_2 | distance from the last surface to the paraxial image | position 2 | 0.7667 | mm | 0.1 | printed | last distance of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space behind surface 6 changes when the two eyepieces are set to the distance of the eyes. The
  light is parallel there, so the picture stays in place. The patent prints the smallest and the
  largest value.
- The table was read by an AI from the text of the patent and traced before it was taken.
