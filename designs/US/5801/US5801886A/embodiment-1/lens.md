# Lens of a magnifying apparatus, 3 elements, 48.4 mm

- lens: US5801886A/embodiment-1
- source: US5801886A
- example: Table 1 in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.39
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Samsung Aerospace Industries, Ltd. from the patent "Image magnification
apparatus". It has 3 elements with spherical surfaces only. The focal length is 48.39 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.8 | 4.98 | 1.4875 / 70.15 | element 1 |
| 2 | -126 | 7.91 | air |  |
| 3 | 15.4 | 5 | 1.4875 / 70.15 | element 2 |
| 4 | -66 | 4 | air |  |
| 5 | -21.95 | 2 | 1.7847 / 25.71 | element 3 |
| 6 | 21.95 | 18.87 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.39 | mm | 0.194 | printed | Table 1 in text.md |
| bf | paraxial focus from the last surface |  | 18.87 | mm | 0.29034 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Clear apertures, surface by surface: 18, 17.8, 15, 13.6, 9.9, 9.1.
- The table was read by an AI from the text of the patent and traced before it was taken.
