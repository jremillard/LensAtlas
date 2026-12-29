# Microscope objective, 8 elements, 1 mm, NA 0.7

- lens: US4184747A/embodiment-6
- source: US4184747A
- example: Embodiment 6
- type: microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.7
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Limited from the patent "Microscope objective". It
has 8 elements with spherical surfaces only. The focal length is 1 mm, the numerical aperture on the
side of the specimen 0.7. The printed magnification is 40.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.4.
- Field: image heights up to 0.08075.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.2313 | 0.1912 | 1.6223 / 53.2 | element 1, patent surface 13 |
| 2 | 5.2779 | 0.7503 | 1.72 / 42.1 | element 2, patent surface 12 |
| 3 | -1.9104 | 4.0201 | air | patent surface 11 |
| 4 | 3.5266 | 0.6867 | 1.4925 / 81.9 | element 3, patent surface 10 |
| 5 | -2.1579 | 0.2418 | 1.80741 / 31.6 | element 4, patent surface 9 |
| 6 | -276.3533 | 0.0349 | air | patent surface 8 |
| 7 | 2.3788 | 0.8602 | 1.4925 / 81.9 | element 5, patent surface 7 |
| 8 | -1.8018 | 0.3042 | 1.58406 / 37 | element 6, patent surface 6 |
| 9 | -13.4725 | 0.0239 | air | patent surface 5 |
| 10 | 1.3574 | 0.4179 | 1.4925 / 81.9 | element 7, patent surface 4 |
| 11 | 6.7428 | 0.0239 | air | patent surface 3 |
| 12 | 0.9872 | 0.9893 | 1.8061 / 40.9 | element 8, patent surface 2 |
| 13 | 0.5416 | 0.1608 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.1608 after the last surface: the paraxial focus is at 0.1625. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 40: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.7 gives an RMS wavefront error of 0.036
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 3.23 in units of the focal
  length, at a magnification of 40, and the light is traced backwards here.
