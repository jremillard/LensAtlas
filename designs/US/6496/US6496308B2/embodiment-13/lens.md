# Microscope relay lens, 5 elements, 56.802 mm

- lens: US6496308B2/embodiment-13
- source: US6496308B2
- example: Embodiment 13
- type: microscope relay lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.802
- wavelength_um: 0.5876
- reading: program

## Description

A microscope relay lens by Olympus Optical Co., Ltd. from the patent "Relay optical system". It has
5 elements with spherical surfaces only. The focal length is 56.802 mm.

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
| 1 | infinity | 15.872 | air |  |
| 2 | -23.73 | 5.936 | 1.69895 / 30.1 | element 1 |
| 3 | 47.648 | 13 | 1.48749 / 70.2 | element 2 |
| 4 | -28.792 | 5.218 | air |  |
| 5 | -123.019 | 7.456 | 1.74077 / 27.8 | element 3 |
| 6 | 381.794 | 12 | 1.713 / 53.9 | element 4 |
| 7 | -62.976 | 2.702 | air |  |
| 8 | 67.135 | 12 | 1.48749 / 70.2 | element 5 |
| 9 | -130.91 | 90.018 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.802 | mm | 0.227 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 90.018 | mm | 0.36 | printed | printed distance to the image |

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
