# Microscope objective, 11 elements, 1 mm

- lens: US4505553A/embodiment-4
- source: US4505553A
- example: Embodiment 4
- type: microscope objective
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective". It has
11 elements with spherical surfaces only. The focal length is 1 mm. The printed magnification is
100.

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
- Entrance pupil diameter 1.86.
- Field: image heights up to 0.0799.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.5562 | 2.3374 | 1.6485 / 53.03 | element 1, patent surface 17 |
| 2 | 2.2392 | 1.3103 | 1.74 / 28.29 | element 2, patent surface 16 |
| 3 | -12.2943 | 0.1489 | air | patent surface 15 |
| 4 | -13.0934 | 1.0542 | 1.6968 / 55.52 | element 3, patent surface 14 |
| 5 | 3.0616 | 2.8059 | 1.43389 / 95.15 | element 4, patent surface 13 |
| 6 | -2.3749 | 0.5837 | 1.64769 / 33.8 | element 5, patent surface 12 |
| 7 | -4.3154 | 0.3693 | air | patent surface 11 |
| 8 | 15.312 | 1.1912 | 1.43389 / 95.15 | element 6, patent surface 10 |
| 9 | -8.4523 | 0.0596 | air | patent surface 9 |
| 10 | 5.4721 | 2.7397 | 1.43389 / 95.15 | element 7, patent surface 8 |
| 11 | -3.2437 | 0.6552 | 1.65412 / 39.7 | element 8, patent surface 7 |
| 12 | 3.9515 | 2.1858 | 1.6583 / 57.33 | element 9, patent surface 6 |
| 13 | -5.2616 | 0.268 | air | patent surface 5 |
| 14 | 4.08 | 1.3763 | 1.497 / 81.61 | element 10, patent surface 4 |
| 15 | 7.1435 | 0.0483 | air | patent surface 3 |
| 16 | 1.055 | 1.2691 | 1.60311 / 60.7 | element 11, patent surface 2 |
| 17 | 0.8641 | 0.2734 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.2734 after the last surface: the paraxial focus is at 0.32995. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 100: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 7.99 in units of the focal
  length, at a magnification of 100, and the light is traced backwards here.
- Aperture: it is 2 × focal length × numerical aperture, with the numerical aperture of 0.93 at the
  plots of the patent.
