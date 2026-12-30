# Microscope relay lens, 4 elements, 30 mm

- lens: US6496308B2/lens-table-1
- source: US6496308B2
- example: Embodiment 1, in text.md
- type: microscope relay lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30
- wavelength_um: 0.5876
- reading: program

## Description

A microscope relay lens by Olympus Optical Co., Ltd. from the patent "Relay optical system". It has
4 elements with spherical surfaces only. The focal length is 30 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use F/8 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 11.1142 | air |  |
| 2 | -30.393 | 4.2 | 1.84666 / 23.78 | element 1 |
| 3 | 30.393 | 10.9 | 1.58913 / 61.14 | element 2 |
| 4 | -30.393 | 1 | air |  |
| 5 | 145.2 | 6.1 | 1.48749 / 70.23 | element 3 |
| 6 | -45.256 | 1 | air |  |
| 7 | 34.698 | 8.4 | 1.48749 / 70.23 | element 4 |
| 8 | -87.355 | 35.93 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30 | mm | 0.12 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens takes the intermediate image of the microscope and makes parallel light of it or forms it
  again. The last distance goes to the exit pupil in the patent. It is also the paraxial focus for
  parallel light from the other side, which is how the lens is traced here.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints 8 as the height of the intermediate image, which is the object of this
  lens in the microscope. Here the light comes parallel from that side, so it is no field height.
- Aperture: the patent prints a numerical aperture of 0.04 on the side of the intermediate image.
  Here the light comes parallel from that side, so it gives no entrance pupil.
