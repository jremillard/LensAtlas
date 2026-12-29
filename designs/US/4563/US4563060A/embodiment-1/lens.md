# Microscope objective, 10 elements, 1 mm, NA 0.4

- lens: US4563060A/embodiment-1
- source: US4563060A
- example: Embodiment 1
- type: microscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective". It has
10 elements with spherical surfaces only. The focal length is 1 mm, the numerical aperture on the
side of the specimen 0.4. The printed magnification is 20.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.
- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.8.
- Field: image heights up to 0.0665.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.7274 | 0.239 | 1.62094 / 37.16 | element 1, patent surface 16 |
| 2 | 10.9735 | 0.302 | 1.80514 / 25.15 | element 2, patent surface 15 |
| 3 | -1.0679 | 0.013 | air | patent surface 14 |
| 4 | 0.7436 | 0.315 | 1.497 / 81.61 | element 3, patent surface 13 |
| 5 | 1.9544 | 0.151 | 1.73997 / 29.7 | element 4, patent surface 12 |
| 6 | 0.6617 | 0.44 | air | patent surface 11 |
| 7 | -0.6749 | 0.365 | 1.73997 / 28.75 | element 5, patent surface 10 |
| 8 | 1.5431 | 0.554 | 1.497 / 81.61 | element 6, patent surface 9 |
| 9 | -1.2709 | 0.088 | air | patent surface 8 |
| 10 | 3.6045 | 0.189 | 1.6889 / 31.56 | element 7, patent surface 7 |
| 11 | 2.6012 | 0.491 | 1.497 / 81.61 | element 8, patent surface 6 |
| 12 | -2.165 | 0.214 | air | patent surface 5 |
| 13 | 2.4991 | 0.403 | 1.497 / 81.61 | element 9, patent surface 4 |
| 14 | -6.9456 | 0.024 | air | patent surface 3 |
| 15 | 1.4178 | 0.315 | 1.77248 / 48.99 | element 10, patent surface 2 |
| 16 | 2.4858 | 1.421 | air | patent surface 1 |
| 17 | infinity | 0.126 | 1.523 / 58.7 | cover glass, index assumed, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.126 after the last surface: the paraxial focus is at 0.047846. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the cover glass is not printed next to the lens. 1.523 is the usual value. No
  expected value of the lens itself depends on it.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 1.33 in units of the focal
  length, at a magnification of 20, and the light is traced backwards here.
