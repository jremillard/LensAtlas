# Microscope relay lens, 5 elements, 80.657 mm

- lens: US6496308B2/embodiment-10
- source: US6496308B2
- example: Embodiment 10
- type: microscope relay lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 80.657
- wavelength_um: 0.5876
- reading: program

## Description

A microscope relay lens by Olympus Optical Co., Ltd. from the patent "Relay optical system". It has
5 elements with spherical surfaces only. The focal length is 80.657 mm.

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
| 1 | infinity | 23.944 | air |  |
| 2 | -29.587 | 6.636 | 1.6727 / 32.1 | element 1 |
| 3 | 55.474 | 3.8 | air |  |
| 4 | -8532.319 | 13.001 | 1.51633 / 64.1 | element 2 |
| 5 | -23.53 | 5.651 | 1.6727 / 32.1 | element 3 |
| 6 | -76.03 | 0.891 | air |  |
| 7 | -116.94 | 10.241 | 1.691 / 54.8 | element 4 |
| 8 | -42.171 | 0.997 | air |  |
| 9 | 110.106 | 12 | 1.48749 / 70.2 | element 5 |
| 10 | -75.694 | 159.93 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 80.657 | mm | 0.323 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 159.93 | mm | 0.64 | printed | printed distance to the image |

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
