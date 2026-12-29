# Microscope relay lens, 4 elements, 71.427 mm

- lens: US6853484B2/embodiment-7
- source: US6853484B2
- example: Embodiment 7
- type: microscope relay lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 71.427
- wavelength_um: 0.5876
- reading: program

## Description

A microscope relay lens by Olympus Corporation from the patent "Relay optical system". It has 4
elements with spherical surfaces only. The focal length is 71.427 mm.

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
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 41.1156 | air |  |
| 2 | -89.8328 | 7.5 | 1.68893 / 31.07 | element 1 |
| 3 | 41.3356 | 3.7277 | air |  |
| 4 | 56.6411 | 11.0304 | 1.497 / 81.54 | element 2 |
| 5 | -31.3968 | 4.6442 | 1.74077 / 27.79 | element 3 |
| 6 | -33.6487 | 0.5 | air |  |
| 7 | 59.6636 | 5.9477 | 1.741 / 52.64 | element 4 |
| 8 | 146.6294 | 88.0016 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 71.4275 | mm | 0.286 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 88.0016 | mm | 0.352 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints 11 as the height of the intermediate image, which is the object of this
  lens in the microscope. Here the light comes parallel from that side, so it is no field height.
- Aperture: the patent prints a numerical aperture of 0.04 on the side of the intermediate image.
  Here the light comes parallel from that side, so it gives no entrance pupil.
