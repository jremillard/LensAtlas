# Microscope objective, 11 elements, 1 mm

- lens: US4505553A/embodiment-1
- source: US4505553A
- example: Embodiment 1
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
- Entrance pupil diameter 1.9.
- Field: image heights up to 0.0787.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.3284 | 0.4886 | 1.762 / 40.7 | element 1, patent surface 17 |
| 2 | 2.0551 | 1.1751 | 1.84666 / 23.88 | element 2, patent surface 16 |
| 3 | -23.0151 | 1.5622 | air | patent surface 15 |
| 4 | 41.117 | 0.47 | 1.651 / 56.15 | element 3, patent surface 14 |
| 5 | 2.7662 | 2.7035 | 1.43389 / 95.15 | element 4, patent surface 13 |
| 6 | -2.6595 | 0.5288 | 1.6134 / 43.84 | element 5, patent surface 12 |
| 7 | -5.083 | 0.0588 | air | patent surface 11 |
| 8 | 10.0795 | 1.4515 | 1.43389 / 95.15 | element 6, patent surface 10 |
| 9 | -9.7082 | 0.0588 | air | patent surface 9 |
| 10 | 4.5466 | 2.3913 | 1.43389 / 95.15 | element 7, patent surface 8 |
| 11 | -4.8696 | 0.899 | 1.6445 / 40.8 | element 8, patent surface 7 |
| 12 | 2.9005 | 2.153 | 1.617 / 62.79 | element 9, patent surface 6 |
| 13 | -7.6294 | 0.0588 | air | patent surface 5 |
| 14 | 2.6031 | 1.1463 | 1.497 / 81.61 | element 10, patent surface 4 |
| 15 | 4.3047 | 0.0495 | air | patent surface 3 |
| 16 | 1.0788 | 1.2472 | 1.618 / 63.38 | element 11, patent surface 2 |
| 17 | 0.8312 | 0.338 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.338 after the last surface: the paraxial focus is at 0.32709. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 100: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 7.87 in units of the focal
  length, at a magnification of 100, and the light is traced backwards here.
- Aperture: it is 2 × focal length × numerical aperture, with the numerical aperture of 0.95 at the
  plots of the patent.
