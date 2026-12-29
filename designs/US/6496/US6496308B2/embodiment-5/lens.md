# Microscope relay lens, 4 elements, 60.35 mm

- lens: US6496308B2/embodiment-5
- source: US6496308B2
- example: Embodiment 5
- type: microscope relay lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 60.35
- wavelength_um: 0.5876
- reading: program

## Description

A microscope relay lens by Olympus Optical Co., Ltd. from the patent "Relay optical system". It has
4 elements with spherical surfaces only. The focal length is 60.35 mm.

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
| 1 | infinity | 35.5987 | air |  |
| 2 | 89.0738 | 4 | 1.69895 / 30.13 | element 1 |
| 3 | 27.0854 | 5.2995 | air |  |
| 4 | 38.2208 | 11 | 1.51633 / 64.14 | element 2 |
| 5 | -27.3767 | 4 | 1.74077 / 27.79 | element 3 |
| 6 | -35.9861 | 1.819 | air |  |
| 7 | -110.2847 | 6 | 1.691 / 54.82 | element 4 |
| 8 | -61.045 | 65.6468 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60.3499 | mm | 0.241 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 65.6468 | mm | 0.263 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens takes the intermediate image of the microscope and makes parallel light of it or forms it
  again. The last distance goes to the exit pupil in the patent. It is also the paraxial focus for
  parallel light from the other side, which is how the lens is traced here.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints 11 as the height of the intermediate image, which is the object of this
  lens in the microscope. Here the light comes parallel from that side, so it is no field height.
- Aperture: the patent prints a numerical aperture of 0.04 on the side of the intermediate image.
  Here the light comes parallel from that side, so it gives no entrance pupil.
