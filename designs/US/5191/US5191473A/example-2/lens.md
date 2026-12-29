# Microscope objective, 8 elements, 16 mm, NA 0.3

- lens: US5191473A/example-2
- source: US5191473A
- example: Example 2
- type: microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16
- numerical_aperture: 0.3
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Objectives". It has 8 elements
with spherical surfaces only. The focal length is 16 mm, the numerical aperture on the side of the
specimen 0.3. The printed magnification is 10.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 9.6.
- Field: image heights up to 1.325.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.296 | 2.95 | 1.497 / 81.6 | element 1, patent surface 13 |
| 2 | -34.676 | 0.15 | air | patent surface 12 |
| 3 | 11.158 | 4.1 | 1.497 / 81.6 | element 2, patent surface 11 |
| 4 | -10.446 | 3 | 1.549 / 45.6 | element 3, patent surface 10 |
| 5 | 5.251 | 5.26 | air | patent surface 9 |
| 6 | -6.556 | 1.5 | 1.498 / 66.8 | element 4, patent surface 8 |
| 7 | 8.021 | 5.83 | 1.497 / 81.6 | element 5, patent surface 7 |
| 8 | -9.683 | 0.78 | air | patent surface 6 |
| 9 | 36.859 | 4.24 | 1.569 / 71.3 | element 6, patent surface 5 |
| 10 | -14.718 | 0.37 | air | patent surface 4 |
| 11 | 15.281 | 5.23 | 1.497 / 81.6 | element 7, patent surface 3 |
| 12 | -12.545 | 2.82 | 1.743 / 49.3 | element 8, patent surface 2 |
| 13 | 360.232 | 11 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16 | mm | 0.064 | printed | table or the text next to it |

## Printed but not compared

- Distance of 11 after the last surface: the paraxial focus is at 10.203. The specimen of the patent
  need not be in the focal plane, because the image can be at a finite distance, and rays far from
  the axis can focus at another place.
- Magnification 10: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.3 gives an RMS wavefront error of 0.182
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints a half field angle of 39.63 degrees, which gives an image height of 13.25
  with the focal length. That height is divided by the magnification of 10 here, because the light
  is traced backwards.
