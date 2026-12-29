# Microscope objective, 7 elements, 1 mm, NA 0.4

- lens: US5708531A/lens-2
- source: US5708531A
- example: Lens table 2 of the patent
- type: microscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Objective lens system". It has 7
elements with spherical surfaces only. The focal length is 1 mm, the numerical aperture on the side
of the specimen 0.4.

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
- Field: image heights up to 0.07.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.414 | 0.26 | 1.43388 / 95.6 | element 1, patent surface 13 |
| 2 | -0.993 | 0.07 | air | patent surface 12 |
| 3 | -0.89 | 0.11 | 1.58267 / 46.5 | element 2, patent surface 11 |
| 4 | -1.29 | 0.13 | 1.61266 / 44.4 | element 3, patent surface 10 |
| 5 | -2.448 | 1.37 | air | patent surface 9 |
| 6 | 0.801 | 0.21 | 1.49782 / 82.6 | element 4, patent surface 8 |
| 7 | -1.323 | 0.07 | 1.62004 / 36.3 | element 5, patent surface 7 |
| 8 | -2.461 | 0.1 | air | patent surface 6 |
| 9 | 0.438 | 0.32 | 1.49782 / 82.6 | element 6, patent surface 5 |
| 10 | -0.774 | 0.16 | 1.59507 / 35.5 | element 7, patent surface 4 |
| 11 | 0.284 | 0.02 | air | patent surface 3 |
| 12 | infinity | 0.03 | 1.45847 / 67.7 | patent surface 2 |
| 13 | infinity | -0.08157 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Working distance 0.02: not a property of the lens alone, because it depends on the tube length or
  tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.4 gives an RMS wavefront error of 0.016
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 0.7 in units of the focal
  length, at a magnification of 10, and the light is traced backwards here.
