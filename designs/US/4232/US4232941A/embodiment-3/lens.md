# Microscope objective, 10 elements, 1 mm, NA 0.4

- lens: US4232941A/embodiment-3
- source: US4232941A
- example: Embodiment 3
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

A microscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
microscopes". It has 10 elements with spherical surfaces only. The focal length is 1 mm, the
numerical aperture on the side of the specimen 0.4. The printed magnification is 10.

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
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6404 | 0.0934 | 1.6134 / 43.84 | element 1, patent surface 16 |
| 2 | 0.7013 | 0.2818 | 1.43389 / 95.15 | element 2, patent surface 15 |
| 3 | -0.9256 | 0.1942 | 1.6134 / 43.84 | element 3, patent surface 14 |
| 4 | -3.4302 | 0.0048 | air | patent surface 13 |
| 5 | 0.5082 | 0.1251 | 1.6393 / 44.88 | element 4, patent surface 12 |
| 6 | 2.9619 | 0.052 | air | patent surface 11 |
| 7 | 0.3457 | 0.1101 | 1.497 / 81.6 | element 5, patent surface 10 |
| 8 | -2.9619 | 0.1619 | 1.6134 / 43.84 | element 6, patent surface 9 |
| 9 | 0.1766 | 0.2453 | air | patent surface 8 |
| 10 | -0.1871 | 0.1755 | 1.74 / 31.7 | element 7, patent surface 7 |
| 11 | 0.8253 | 0.1176 | 1.43389 / 95.15 | element 8, patent surface 6 |
| 12 | -0.2822 | 0.0048 | air | patent surface 5 |
| 13 | 0.624 | 0.0703 | 1.497 / 81.6 | element 9, patent surface 4 |
| 14 | -0.558 | 0.0048 | air | patent surface 3 |
| 15 | 0.3149 | 0.2882 | 1.78472 / 25.71 | element 10, patent surface 2 |
| 16 | 0.3679 | 0.0988 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.0988 after the last surface: the paraxial focus is at 0.0040006. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 10: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.4 gives an RMS wavefront error of 0.001
  waves on the axis, at the best focus, with the specimen at the printed working distance and the
  image at a finite distance. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to a field number of 30, but the table is scaled to
  a focal length of 1 and the patent does not print the real one.
