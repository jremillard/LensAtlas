# Microscope tube lens, 5 elements, 100 mm

- lens: US4491394A/embodiment-3
- source: US4491394A
- example: Embodiment 3 in text.md
- type: microscope tube lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Olympus that forms the picture behind a microscope objective of the infinity kind. The
light comes from the objective as parallel bundles. The exit pupil of the objective stands 40.3 in
front of the lens (printed "pupil position"). All lengths are for a focal length of 100.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 40.3 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.702 | 2.08 | 1.603 / 60.7 | element 1 |
| 2 | -125.711 | 0.35 | air |  |
| 3 | 16.565 | 3.47 | 1.603 / 60.7 | element 2 |
| 4 | -16.665 | 0.69 | 1.626 / 35.7 | element 3 |
| 5 | 20.226 | 1.39 | air |  |
| 6 | -212.052 | 2.78 | 1.596 / 39.2 | element 4 |
| 7 | -12.972 | 1.25 | 1.548 / 62.8 | element 5 |
| 8 | 11.706 | 63.7 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 3 in text.md |
| bf | paraxial focus from the last surface |  | 63.7 | mm | 0.45 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indexes are printed with three decimals.
- The table was read by an AI from the text of the patent and traced before it was taken.
