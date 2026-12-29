# Microscope tube lens, 6 elements, 180 mm

- lens: US9069182B2/embodiment-2
- source: US9069182B2
- example: Embodiment 2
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
| 1 | infinity | 112 | air |  |
| 2 | 46.801 | 7 | 1.497 / 81.54 | element 1 |
| 3 | 335.831 | 1 | air |  |
| 4 | 55.814 | 9.32 | 1.48749 / 70.23 | element 2 |
| 5 | 97.109 | 9.3 | 1.6134 / 44.27 | element 3 |
| 6 | 29.264 | 17.663 | air |  |
| 7 | -27.917 | 6.5 | 1.65412 / 39.68 | element 4 |
| 8 | -32.425 | 31.625 | air |  |
| 9 | 80 | 6.1 | 1.7859 / 44.2 | element 5 |
| 10 | -109.972 | 5 | 1.64769 / 33.79 | element 6 |
| 11 | 103.327 | 106.404 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 106.404 | mm | 0.426 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: it follows from the numerical aperture of 0.04 on the side of the image.
