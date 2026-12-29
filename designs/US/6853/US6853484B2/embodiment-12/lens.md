# Microscope relay lens, 5 elements, 75.355 mm

- lens: US6853484B2/embodiment-12
- source: US6853484B2
- example: Embodiment 12
- type: microscope relay lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 75.355
- wavelength_um: 0.5876
- reading: program

## Description

A microscope relay lens by Olympus Corporation from the patent "Relay optical system". It has 5
elements with spherical surfaces only. The focal length is 75.355 mm.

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
| 1 | infinity | 19.51 | air |  |
| 2 | -17.412 | 6.237 | 1.6668 / 33 | element 1 |
| 3 | 68.007 | 1.984 | air |  |
| 4 | 186.835 | 12 | 1.497 / 81.5 | element 2 |
| 5 | -27.475 | 5.338 | air |  |
| 6 | -65.184 | 8.384 | 1.69895 / 30.1 | element 3 |
| 7 | 6455.163 | 12 | 1.71999 / 50.2 | element 4 |
| 8 | -56.655 | 2.554 | air |  |
| 9 | 82.158 | 12 | 1.497 / 81.5 | element 5 |
| 10 | -121.624 | 159.616 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 75.355 | mm | 0.301 | printed | table or the text next to it |

## Printed but not compared

- Distance of 159.616 after the last surface: the paraxial focus is at 158.8. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints 10 as the height of the intermediate image, which is the object of this
  lens in the microscope. Here the light comes parallel from that side, so it is no field height.
- Aperture: the patent prints a numerical aperture of 0.04 on the side of the intermediate image.
  Here the light comes parallel from that side, so it gives no entrance pupil.
