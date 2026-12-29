# Microscope tube lens, 3 elements, 211.68 mm

- lens: US7072119B2/numerical-data-6
- source: US7072119B2
- example: Numerical data 6
- type: microscope tube lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 211.68
- wavelength_um: 0.5876
- reading: program

## Description

A microscope tube lens by Olympus Corporation from the patent "Afocal zoom lens for microscopes". It
has 3 elements with spherical surfaces only. The focal length is 211.68 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use F/8 for drawings.
- Field: image heights up to 11.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.966 | 3 | 1.51742 / 52.43 | element 1 |
| 2 | 134.562 | 2.08 | air |  |
| 3 | 31.192 | 3.5 | 1.48749 / 70.23 | element 2 |
| 4 | 340.249 | 2 | 1.58267 / 46.42 | element 3 |
| 5 | 24.76 | 22 | air |  |
| 6 | infinity | 100 | 1.51633 / 64.14 |  |
| 7 | infinity | 0 | air |  |
| 8 | infinity | 65 | 1.56883 / 56.36 |  |
| 9 | infinity | 53.2061 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 211.675 | mm | 0.847 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 53.2061 | mm | 0.213 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to this height.
