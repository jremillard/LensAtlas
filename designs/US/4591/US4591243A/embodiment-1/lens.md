# Microscope objective, 11 elements, 1 mm, NA 0.5

- lens: US4591243A/embodiment-1
- source: US4591243A
- example: Embodiment 1
- type: microscope objective
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.5
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective". It has
11 elements with spherical surfaces only. The focal length is 1 mm, the numerical aperture on the
side of the specimen 0.5. The printed magnification is 40.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.
- Field: image heights up to 0.069.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.216 | 0.719 | 1.726 / 53.56 | element 1, patent surface 17 |
| 2 | 1.6982 | 0.745 | 1.78472 / 25.68 | element 2, patent surface 16 |
| 3 | -1.8617 | 0.026 | air | patent surface 15 |
| 4 | -32.062 | 0.34 | 1.497 / 81.61 | element 3, patent surface 14 |
| 5 | -1.6744 | 0.183 | 1.71736 / 29.51 | element 4, patent surface 13 |
| 6 | 3.4885 | 1.151 | air | patent surface 12 |
| 7 | -9.1009 | 0.492 | 1.74 / 31.7 | element 5, patent surface 11 |
| 8 | 4.13 | 1.203 | 1.497 / 81.61 | element 6, patent surface 10 |
| 9 | -3.4966 | 0.392 | air | patent surface 9 |
| 10 | 6.1119 | 1.02 | 1.6779 / 55.33 | element 7, patent surface 8 |
| 11 | -2.41 | 0.429 | 1.6445 / 40.8 | element 8, patent surface 7 |
| 12 | 2.7803 | 1.396 | 1.43389 / 95.15 | element 9, patent surface 6 |
| 13 | -7.4367 | 0.392 | air | patent surface 5 |
| 14 | 3.8062 | 0.706 | 1.497 / 81.61 | element 10, patent surface 4 |
| 15 | -10.9273 | 0.052 | air | patent surface 3 |
| 16 | 2.2539 | 0.662 | 1.7725 / 49.66 | element 11, patent surface 2 |
| 17 | 3.4982 | 2.206 | air | patent surface 1 |
| 18 | infinity | 0.262 | 1.523 / 58.7 | cover glass, index assumed, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.262 after the last surface: the paraxial focus is at 0.22344. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 40: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the cover glass is not printed next to the lens. 1.523 is the usual value. No
  expected value of the lens itself depends on it.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 2.76 in units of the focal
  length, at a magnification of 40, and the light is traced backwards here.
