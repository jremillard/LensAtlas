# Microscope tube lens, 4 elements, 204 mm

- lens: US5636058A/table-1
- source: US5636058A
- example: Table 1
- type: microscope tube lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 204
- wavelength_um: 0.5876
- reading: program

## Description

A microscope tube lens by Nikon Corporation from the patent "Microscope objective lens and
microscope using the same". It has 4 elements with spherical surfaces only. The focal length is 204
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 2.53.
- Field: image heights up to 9.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52 | 6.5 | 1.6172 / 54 | element 1 |
| 2 | -87 | 2 | 1.7495 / 35.2 | element 2 |
| 3 | 350 | 8.5 | air |  |
| 4 | 49 | 5 | 1.66755 / 42 | element 3 |
| 5 | infinity | 2.5 | 1.61266 / 44.4 | element 4 |
| 6 | 31 | 158.78 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 204 | mm | 0.816 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 158.78 | mm | 0.635 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to this height.
- Aperture: it is 2 × focal length × numerical aperture of the objective, 2 × 1.33 × 0.95.
