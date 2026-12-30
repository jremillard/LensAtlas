# Microscope tube lens, 3 elements, 100 mm

- lens: US4491394A/embodiment-1
- source: US4491394A
- example: Embodiment 1 in text.md
- type: microscope tube lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Olympus that forms the picture behind a microscope objective of the infinity kind. The
light comes from the objective as parallel bundles. The exit pupil of the objective stands 51.7 in
front of the lens (printed "pupil position"). All lengths are for a focal length of 100.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 51.7 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.098 | 2.22 | 1.488 / 70.2 | element 1 |
| 2 | -68.186 | 1.11 | air |  |
| 3 | -31.942 | 1.11 | 1.74 / 28.3 | element 2 |
| 4 | -67.9 | 8.33 | air |  |
| 5 | 24.407 | 1 | 1.488 / 70.2 | element 3 |
| 6 | 10.912 | 66.1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 1 in text.md |
| bf | paraxial focus from the last surface |  | 66.1 | mm | 0.45 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 1 is printed as 16.398, in the claim as well. Used here:
  16.098. With it the focal length is 99.99 and the image distance 66.15; with 16.398 they are 107.9
  and 72.1.
- The indexes are printed with three decimals.
- The table was read by an AI from the text of the patent and traced before it was taken.
