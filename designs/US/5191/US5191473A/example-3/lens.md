# Microscope objective, 8 elements, 15.71 mm, NA 0.3

- lens: US5191473A/example-3
- source: US5191473A
- example: Example 3
- type: microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.71
- numerical_aperture: 0.3
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Objectives". It has 8 elements
with spherical surfaces only. The focal length is 15.71 mm, the numerical aperture on the side of
the specimen 0.3. The printed magnification is 10.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 9.426.
- Field: image heights up to 1.325.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.308 | 2.74 | 1.85 / 32.3 | element 1, patent surface 13 |
| 2 | -64.411 | 0.15 | air | patent surface 12 |
| 3 | 9.877 | 4.15 | 1.497 / 81.6 | element 2, patent surface 11 |
| 4 | -11.917 | 1.5 | 1.527 / 51.1 | element 3, patent surface 10 |
| 5 | 5.282 | 5.56 | air | patent surface 9 |
| 6 | -6.82 | 1.5 | 1.508 / 60.8 | element 4, patent surface 8 |
| 7 | 12.158 | 5.8 | 1.497 / 81.6 | element 5, patent surface 7 |
| 8 | -9.768 | 0.15 | air | patent surface 6 |
| 9 | 29.392 | 6.76 | 1.569 / 71.3 | element 6, patent surface 5 |
| 10 | -15.296 | 0.55 | air | patent surface 4 |
| 11 | 15.107 | 5.29 | 1.497 / 81.6 | element 7, patent surface 3 |
| 12 | -12.279 | 3 | 1.749 / 35.3 | element 8, patent surface 2 |
| 13 | 103.185 | 10 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.71 | mm | 0.0628 | printed | table or the text next to it |

## Printed but not compared

- Distance of 10 after the last surface: the paraxial focus is at 9.1056. The specimen of the patent
  need not be in the focal plane, because the image can be at a finite distance, and rays far from
  the axis can focus at another place.
- Magnification 10: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.3 gives an RMS wavefront error of 0.104
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints a half field angle of 40.15 degrees, which gives an image height of 13.25
  with the focal length. That height is divided by the magnification of 10 here, because the light
  is traced backwards.
