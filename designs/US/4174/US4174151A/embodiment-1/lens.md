# Microscope objective, 6 elements, 1 mm, NA 0.4

- lens: US4174151A/embodiment-1
- source: US4174151A
- example: Embodiment 1
- type: microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective lens
system". It has 6 elements with spherical surfaces only. The focal length is 1 mm, the numerical
aperture on the side of the specimen 0.4. The printed magnification is 20.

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
| 1 | -0.981 | 0.403 | 1.71736 / 29.51 | element 1, patent surface 10 |
| 2 | -1.8588 | 0.462 | air | patent surface 9 |
| 3 | 5.0035 | 0.1938 | 1.66998 / 39.32 | element 2, patent surface 8 |
| 4 | 3.4138 | 0.3645 | 1.4925 / 81.9 | element 3, patent surface 7 |
| 5 | -1.9185 | 1.2436 | air | patent surface 6 |
| 6 | 1.9863 | 0.3722 | 1.4925 / 81.9 | element 4, patent surface 5 |
| 7 | -1.2677 | 0.1643 | 1.78472 / 25.71 | element 5, patent surface 4 |
| 8 | -5.3927 | 0.0193 | air | patent surface 3 |
| 9 | 0.9012 | 0.2862 | 1.79952 / 42.24 | element 6, patent surface 2 |
| 10 | 2.5417 | 0.7632 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.7632 after the last surface: the paraxial focus is at 0.7976. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.4 gives an RMS wavefront error of 0.002
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
