# Microscope tube lens, 4 elements, 180 mm

- lens: US7982961B2/table-4
- source: US7982961B2
- example: Table 4
- type: microscope tube lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 180
- wavelength_um: 0.5876
- reading: program

## Description

A microscope tube lens by Olympus Corporation from the patent "Dry-type microscope objective lens".
It has 4 elements with spherical surfaces only. The focal length is 180 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 16.2.
- Field: image heights up to 15.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.4357 | 8.5 | 1.497 / 81.54 | element 1 |
| 2 | -67.2328 | 3.8 | 1.72047 / 34.71 | element 2 |
| 3 | -640.476 | 10.2859 | air |  |
| 4 | 44.0586 | 8.5 | 1.72342 / 37.95 | element 3 |
| 5 | -113.8863 | 4.4 | 1.6134 / 44.27 | element 4 |
| 6 | 28.0371 | 129.5618 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 129.5618 | mm | 0.518 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to this height.
- Aperture: it is 2 × focal length × numerical aperture of the objective, 2 × 8.99 × 0.9.
