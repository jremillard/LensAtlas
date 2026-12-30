# Microscope tube lens, 4 elements, 100 mm

- lens: US4491394A/embodiment-2
- source: US4491394A
- example: Embodiment 2 in text.md
- type: microscope tube lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Olympus that forms the picture behind a microscope objective of the infinity kind. The
light comes from the objective as parallel bundles. The exit pupil of the objective stands 50.8 in
front of the lens (printed "pupil position"). All lengths are for a focal length of 100.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 50.8 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1010.977 | 1.39 | 1.639 / 55.4 | element 1 |
| 2 | -29.922 | 0.28 | air |  |
| 3 | 9.319 | 2.5 | 1.639 / 55.4 | element 2 |
| 4 | -15.701 | 0.89 | 1.596 / 39.2 | element 3 |
| 5 | 19.347 | 1.33 | air |  |
| 6 | -56.805 | 1.55 | 1.589 / 53.2 | element 4 |
| 7 | 7.979 | 66.2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 2 in text.md |
| bf | paraxial focus from the last surface |  | 66.2 | mm | 0.45 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indexes are printed with three decimals.
- The table was read by an AI from the text of the patent and traced before it was taken.
