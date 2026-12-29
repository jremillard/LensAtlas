# Microscope objective, 5 elements, 1 mm, NA 0.13

- lens: US4146304A/embodiment-1
- source: US4146304A
- example: Embodiment 1
- type: microscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.13
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective". It has 5
elements with spherical surfaces only. The focal length is 1 mm, the numerical aperture on the side
of the specimen 0.13. The printed magnification is 4.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.26.
- Field: image heights up to 0.1287.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9174 | 0.0526 | 1.51728 / 69.56 | element 1, patent surface 9 |
| 2 | 10.7743 | 0.0035 | air | patent surface 8 |
| 3 | 0.4608 | 0.0817 | 1.4925 / 81.9 | element 2, patent surface 7 |
| 4 | -0.6727 | 0.0869 | 1.62588 / 35.7 | element 3, patent surface 6 |
| 5 | 0.7925 | 0.3404 | air | patent surface 5 |
| 6 | 1.1821 | 0.1291 | 1.834 / 37.19 | element 4, patent surface 4 |
| 7 | -0.8103 | 0.1183 | air | patent surface 3 |
| 8 | -0.3159 | 0.0351 | 1.48749 / 70.15 | element 5, patent surface 2 |
| 9 | 0.6871 | 0.5114 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.5114 after the last surface: the paraxial focus is at 0.26514. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 4: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.13 gives an RMS wavefront error of 0.001
  waves on the axis, at the best focus, with the specimen at the printed working distance and the
  image at a finite distance. This is a check of the reading, not a printed value.
- Field: the plots of the patent end at 30, without saying of what. It is taken as the field number,
  at a magnification of 4. The table is scaled to a focal length of 1. The patent does not print the
  real focal length. It follows as 29.14 from the working distance of 14.9 mm in the text. The
  height here is half the field number, divided by both.
