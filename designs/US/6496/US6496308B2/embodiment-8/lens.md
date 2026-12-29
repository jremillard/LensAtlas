# Microscope relay lens, 5 elements, 48.149 mm

- lens: US6496308B2/embodiment-8
- source: US6496308B2
- example: Embodiment 8
- type: microscope relay lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.149
- wavelength_um: 0.5876
- reading: program

## Description

A microscope relay lens by Olympus Optical Co., Ltd. from the patent "Relay optical system". It has
5 elements with spherical surfaces only. The focal length is 48.149 mm.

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
| 1 | infinity | 16.525 | air |  |
| 2 | -161.132 | 4 | 1.6727 / 32.1 | element 1 |
| 3 | 59.307 | 3.834 | air |  |
| 4 | 164.121 | 11.5 | 1.51633 / 64.1 | element 2 |
| 5 | -17.261 | 5 | 1.6727 / 32.1 | element 3 |
| 6 | -70.64 | 0.897 | air |  |
| 7 | -146.124 | 8.5 | 1.691 / 54.8 | element 4 |
| 8 | -42.677 | 1.179 | air |  |
| 9 | 83.91 | 9 | 1.48749 / 70.2 | element 5 |
| 10 | -70.958 | 60.042 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.149 | mm | 0.193 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 60.042 | mm | 0.24 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens takes the intermediate image of the microscope and makes parallel light of it or forms it
  again. The last distance goes to the exit pupil in the patent. It is also the paraxial focus for
  parallel light from the other side, which is how the lens is traced here.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints 10 as the height of the intermediate image, which is the object of this
  lens in the microscope. Here the light comes parallel from that side, so it is no field height.
- Aperture: the patent prints a numerical aperture of 0.04 on the side of the intermediate image.
  Here the light comes parallel from that side, so it gives no entrance pupil.
