# Microscope relay lens, 4 elements, 31.704 mm

- lens: US6496308B2/embodiment-4
- source: US6496308B2
- example: Embodiment 4
- type: microscope relay lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 31.704
- wavelength_um: 0.5876
- reading: program

## Description

A microscope relay lens by Olympus Optical Co., Ltd. from the patent "Relay optical system". It has
4 elements with spherical surfaces only. The focal length is 31.704 mm.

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
| 1 | infinity | 11.8417 | air |  |
| 2 | 32.1231 | 4 | 1.69895 / 30.13 | element 1 |
| 3 | 20.1111 | 3.0925 | air |  |
| 4 | 55.7176 | 10.6575 | 1.51633 / 64.14 | element 2 |
| 5 | -16.7356 | 3.8973 | 1.74077 / 27.79 | element 3 |
| 6 | -43.392 | 1 | air |  |
| 7 | 55.3289 | 9.0162 | 1.691 / 54.82 | element 4 |
| 8 | -39.7557 | 30.1409 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.7042 | mm | 0.127 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 30.1409 | mm | 0.121 | printed | printed distance to the image |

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
