# Microscope objective, 9 elements, 16.75 mm, NA 0.45

- lens: US5191473A/example-1
- source: US5191473A
- example: Example 1
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.75
- numerical_aperture: 0.45
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Objectives". It has 9 elements
with spherical surfaces only. The focal length is 16.75 mm, the numerical aperture on the side of
the specimen 0.45. The printed magnification is 10.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 15.075.
- Field: image heights up to 1.325.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.28 | 3.63 | 1.639 / 55.4 | element 1, patent surface 15 |
| 2 | -54.235 | 0.15 | air | patent surface 14 |
| 3 | 9.606 | 4.95 | 1.439 / 95 | element 2, patent surface 13 |
| 4 | -40.37 | 3 | 1.676 / 37.5 | element 3, patent surface 12 |
| 5 | 6.281 | 4.5 | air | patent surface 11 |
| 6 | -7.201 | 2.84 | 1.498 / 66.8 | element 4, patent surface 10 |
| 7 | 11.334 | 5.99 | 1.439 / 95 | element 5, patent surface 9 |
| 8 | -11.227 | 2.52 | air | patent surface 8 |
| 9 | 23.794 | 4.78 | 1.439 / 95 | element 6, patent surface 7 |
| 10 | -17.018 | 0.78 | air | patent surface 6 |
| 11 | 13.747 | 3.88 | 1.439 / 95 | element 7, patent surface 5 |
| 12 | -912.162 | 0.17 | air | patent surface 4 |
| 13 | 7.93 | 5.14 | 1.439 / 95 | element 8, patent surface 3 |
| 14 | -22.517 | 1.76 | 1.652 / 58.5 | element 9, patent surface 2 |
| 15 | 7.35 | 3 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.75 | mm | 0.067 | printed | table or the text next to it |

## Printed but not compared

- Distance of 3 after the last surface: the paraxial focus is at 2.2145. The specimen of the patent
  need not be in the focal plane, because the image can be at a finite distance, and rays far from
  the axis can focus at another place.
- Magnification 10: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a half field angle of 38.35 degrees, which gives an image height of 13.25
  with the focal length. That height is divided by the magnification of 10 here, because the light
  is traced backwards.
