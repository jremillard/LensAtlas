# Microscope objective, 7 elements, 1 mm, NA 0.65

- lens: US4212515A/embodiment-3
- source: US4212515A
- example: Embodiment 3
- type: microscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.65
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Wide-visual-field microscope
objective lens system". It has 7 elements with spherical surfaces only. The focal length is 1 mm,
the numerical aperture on the side of the specimen 0.65. The printed magnification is 20.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.3.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.0544 | 0.315 | 1.68065 / 37.39 | element 1, patent surface 12 |
| 2 | -2.3931 | 0.5732 | 1.618 / 63.38 | element 2, patent surface 11 |
| 3 | -2.1991 | 0.0382 | air | patent surface 10 |
| 4 | 3.7216 | 0.3057 | 1.4925 / 81.9 | element 3, patent surface 9 |
| 5 | -3.5894 | 3.197 | air | patent surface 8 |
| 6 | 2.1415 | 0.3189 | 1.48656 / 84.47 | element 4, patent surface 7 |
| 7 | -1.3626 | 0.1172 | 1.74077 / 27.79 | element 5, patent surface 6 |
| 8 | -6.2374 | 0.0102 | air | patent surface 5 |
| 9 | 0.9778 | 0.2135 | 1.48656 / 84.47 | element 6, patent surface 4 |
| 10 | 8.5516 | 0.0115 | air | patent surface 3 |
| 11 | 0.7942 | 0.7056 | 1.757 / 47.87 | element 7, patent surface 2 |
| 12 | 0.3806 | 0.2356 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.2356 after the last surface: the paraxial focus is at 0.19993. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.65 gives an RMS wavefront error of 0.079
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to a field number of 30, but the table is scaled to
  a focal length of 1 and the patent does not print the real one.
