# Microscope tube lens, 6 elements, 180 mm

- lens: US9069182B2/embodiment-1
- source: US9069182B2
- example: Embodiment 1
- type: microscope tube lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 180
- wavelength_um: 0.5876
- reading: program

## Description

A microscope tube lens by OLYMPUS CORPORATION from the patent "Tube lens, imaging optical system and
microscope". It has 6 elements with spherical surfaces only. The focal length is 180 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 14.4.
- Field: image heights up to 15.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 162 | air |  |
| 2 | 40.155 | 9.67 | 1.497 / 81.54 | element 1 |
| 3 | -328.499 | 1 | air |  |
| 4 | 88.849 | 8.63 | 1.48749 / 70.23 | element 2 |
| 5 | -51.485 | 8.02 | 1.51633 / 64.14 | element 3 |
| 6 | 31.708 | 13.631 | air |  |
| 7 | -29.997 | 4.3 | 1.65412 / 39.68 | element 4 |
| 8 | -70.859 | 35.335 | air |  |
| 9 | 98.904 | 7.2 | 1.741 / 52.64 | element 5 |
| 10 | -109.832 | 2.084 | air |  |
| 11 | -57.015 | 5.9 | 1.72151 / 29.23 | element 6 |
| 12 | -91.13 | 109.232 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 109.232 | mm | 0.437 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: it follows from the numerical aperture of 0.04 on the side of the image.
