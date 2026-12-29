# Microscope tube lens, 4 elements, 179.99 mm

- lens: US6674582B2/lens-1
- source: US6674582B2
- example: Lens table 16 of the patent
- type: microscope tube lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 179.99
- wavelength_um: 0.5876
- reading: program

## Description

A microscope tube lens by Olympus Corporation from the patent "Microscope zoom objective lens". It
has 4 elements with spherical surfaces only. The focal length is 179.99 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use F/8 for drawings.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.7541 | 7.7321 | 1.48749 / 70.21 | element 1 |
| 2 | -37.5679 | 3.4742 | 1.8061 / 40.95 | element 2 |
| 3 | -102.8477 | 0.6973 | air |  |
| 4 | 84.3099 | 6.0238 | 1.834 / 37.17 | element 3 |
| 5 | -50.71 | 3.0298 | 1.6445 / 40.82 | element 4 |
| 6 | 40.6619 | 157.04291 | air | to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 179.994 | mm | 0.72 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
