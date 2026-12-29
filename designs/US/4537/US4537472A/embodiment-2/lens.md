# Microscope objective, 13 elements, 1 mm, NA 1.4

- lens: US4537472A/embodiment-2
- source: US4537472A
- example: Embodiment 2
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 1.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
microscopes". It has 13 elements with spherical surfaces only. The focal length is 1 mm, the
numerical aperture on the side of the specimen 1.4. The printed magnification is 60. It is an
immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 2.8.
- Field: image heights up to 0.082.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1 | 1.518 | 1.5927 / 35.3 | element 1, patent surface 19 |
| 2 | -3.782 | 0.376 | 1.6968 / 56.5 | element 2, patent surface 18 |
| 3 | 1.37 | 0.912 | air | patent surface 17 |
| 4 | -1.249 | 1.412 | 1.5213 / 52.6 | element 3, patent surface 16 |
| 5 | 5.282 | 1.606 | 1.497 / 81.6 | element 4, patent surface 15 |
| 6 | -2.436 | 0.044 | air | patent surface 14 |
| 7 | -101.671 | 0.438 | 1.5213 / 52.6 | element 5, patent surface 13 |
| 8 | 3.571 | 2.445 | 1.43389 / 95.2 | element 6, patent surface 12 |
| 9 | -2.662 | 0.475 | 1.71852 / 33.5 | element 7, patent surface 11 |
| 10 | -4.798 | 0.044 | air | patent surface 10 |
| 11 | 4.388 | 2.617 | 1.43389 / 95.2 | element 8, patent surface 9 |
| 12 | -3.736 | 0.573 | 1.6445 / 40.8 | element 9, patent surface 8 |
| 13 | 3.288 | 2.416 | 1.651 / 56.2 | element 10, patent surface 7 |
| 14 | -6.734 | 0.037 | air | patent surface 6 |
| 15 | 2.215 | 1.15 | 1.617 / 62.8 | element 11, patent surface 5 |
| 16 | 3.358 | 0.031 | air | patent surface 4 |
| 17 | 1.302 | 1.369 | 1.883 / 40.8 | element 12, patent surface 3 |
| 18 | 0.593 | 0.248 | 1.51633 / 64.2 | element 13, patent surface 2 |
| 19 | infinity | 0.043 | 1.515 / 43 | patent surface 1, immersion oil, index assumed, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.043 after the last surface: the paraxial focus is at 0.083853. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 60: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not give the index of the immersion oil. The value here is a usual one. No
  expected value depends on it.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 4.92 in units of the focal
  length, at a magnification of 60, and the light is traced backwards here.
