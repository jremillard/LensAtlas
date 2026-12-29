# Microscope objective, 8 elements, 1 mm, NA 0.7

- lens: US4184747A/embodiment-3
- source: US4184747A
- example: Embodiment 3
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
- Field: image heights up to 0.08725.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.2984 | 0.2558 | 1.62041 / 60.3 | element 1, patent surface 13 |
| 2 | 4.3117 | 1.0591 | 1.72 / 48.6 | element 2, patent surface 12 |
| 3 | -2.2152 | 4.445 | air | patent surface 11 |
| 4 | 4.1418 | 0.737 | 1.4925 / 81.9 | element 3, patent surface 10 |
| 5 | -2.3097 | 0.2345 | 1.80741 / 31.6 | element 4, patent surface 9 |
| 6 | -18.3411 | 0.0386 | air | patent surface 8 |
| 7 | 2.3135 | 0.8902 | 1.4925 / 81.9 | element 5, patent surface 7 |
| 8 | -1.9565 | 0.2111 | 1.57501 / 41.6 | element 6, patent surface 6 |
| 9 | 16.4591 | 0.0015 | air | patent surface 5 |
| 10 | 1.5183 | 0.3882 | 1.4925 / 81.9 | element 7, patent surface 4 |
| 11 | 10.8395 | 0.0057 | air | patent surface 3 |
| 12 | 1.109 | 1.1255 | 1.804 / 46.6 | element 8, patent surface 2 |
| 13 | 0.6138 | 0.1787 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.1787 after the last surface: the paraxial focus is at 0.18227. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 40: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.7 gives an RMS wavefront error of 0.028
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 3.49 in units of the focal
  length, at a magnification of 40, and the light is traced backwards here.
