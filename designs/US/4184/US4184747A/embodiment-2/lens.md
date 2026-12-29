# Microscope objective, 8 elements, 1 mm, NA 0.7

- lens: US4184747A/embodiment-2
- source: US4184747A
- example: Embodiment 2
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
- Field: image heights up to 0.08225.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.3126 | 0.2486 | 1.61484 / 51.8 | element 1, patent surface 13 |
| 2 | 4.6592 | 1.0278 | 1.72 / 42.7 | element 2, patent surface 12 |
| 3 | -2.2353 | 4.2798 | air | patent surface 11 |
| 4 | 5.4291 | 0.6823 | 1.4925 / 81.9 | element 3, patent surface 10 |
| 5 | -2.4781 | 0.2415 | 1.8074 / 35.4 | element 4, patent surface 9 |
| 6 | -11.9166 | 0.0373 | air | patent surface 8 |
| 7 | 2.1959 | 0.8817 | 1.43389 / 95.2 | element 5, patent surface 7 |
| 8 | -2.1418 | 0.2369 | 1.57501 / 31.3 | element 6, patent surface 6 |
| 9 | -225.0088 | 0.0263 | air | patent surface 5 |
| 10 | 1.5078 | 0.4025 | 1.4925 / 81.9 | element 7, patent surface 4 |
| 11 | 7.9397 | 0.0258 | air | patent surface 3 |
| 12 | 1.0928 | 1.1273 | 1.804 / 46.6 | element 8, patent surface 2 |
| 13 | 0.6174 | 0.1775 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.1775 after the last surface: the paraxial focus is at 0.17981. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 40: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.7 gives an RMS wavefront error of 0.034
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 3.29 in units of the focal
  length, at a magnification of 40, and the light is traced backwards here.
