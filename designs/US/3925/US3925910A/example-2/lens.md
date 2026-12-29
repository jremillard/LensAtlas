# Microscope objective, 9 elements, 10.26 mm, NA 0.4

- lens: US3925910A/example-2
- source: US3925910A
- example: Example 2
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.26
- numerical_aperture: 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Company Limited from the patent "Objective lens systems
for use in microscopes". It has 9 elements with spherical surfaces only. The focal length is 10.26
mm, the numerical aperture on the side of the specimen 0.4. The printed magnification is 20.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.208.
- Field: image heights up to 0.775.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.1 | 4.27 | 1.58144 / 40.75 | element 1, patent surface 15 |
| 2 | -10.15 | 7 | air | patent surface 14 |
| 3 | 18.95 | 3.3 | 1.48656 / 84.47 | element 2, patent surface 13 |
| 4 | -16.96 | 0.25 | air | patent surface 12 |
| 5 | 6.11 | 4.05 | 1.48656 / 84.47 | element 3, patent surface 11 |
| 6 | -23.38 | 0.99 | 1.57309 / 42.57 | element 4, patent surface 10 |
| 7 | 3.71 | 3.2 | air | patent surface 9 |
| 8 | -4.29 | 3.07 | 1.6393 / 44.88 | element 5, patent surface 8 |
| 9 | 9.58 | 3.46 | 1.618 / 63.38 | element 6, patent surface 7 |
| 10 | -7.85 | 0.37 | air | patent surface 6 |
| 11 | 11.28 | 2.33 | 1.48656 / 84.47 | element 7, patent surface 5 |
| 12 | -12.17 | 1.02 | 1.54869 / 45.55 | element 8, patent surface 4 |
| 13 | -26.22 | 0.15 | air | patent surface 3 |
| 14 | 5.1 | 2.21 | 1.56384 / 60.81 | element 9, patent surface 2 |
| 15 | 8.33 | 5.3 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.26 | mm | 0.041 | printed | table or the text next to it |

## Printed but not compared

- Distance of 5.3 after the last surface: the paraxial focus is at 4.7897. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.4 gives an RMS wavefront error of 0.016
  waves on the axis, at the best focus, with the specimen at the printed working distance and the
  image at a finite distance. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 15.5, at a magnification of
  20, and the light is traced backwards here.
