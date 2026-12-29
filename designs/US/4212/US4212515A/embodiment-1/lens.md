# Microscope objective, 7 elements, 1 mm, NA 0.46

- lens: US4212515A/embodiment-1
- source: US4212515A
- example: Embodiment 1
- type: microscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.46
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Wide-visual-field microscope
objective lens system". It has 7 elements with spherical surfaces only. The focal length is 1 mm,
the numerical aperture on the side of the specimen 0.46. The printed magnification is 20.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.92.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.0903 | 0.3111 | 1.6134 / 43.84 | element 1, patent surface 12 |
| 2 | 86.2812 | 0.5401 | 1.6779 / 55.33 | element 2, patent surface 11 |
| 3 | -2.5059 | 0.0628 | air | patent surface 10 |
| 4 | 3.0944 | 0.3014 | 1.497 / 81.6 | element 3, patent surface 9 |
| 5 | -4.9513 | 3.1525 | air | patent surface 8 |
| 6 | 4.9268 | 0.3145 | 1.497 / 81.6 | element 4, patent surface 7 |
| 7 | -1.1203 | 0.1155 | 1.7618 / 27.11 | element 5, patent surface 6 |
| 8 | -3.6804 | 0.01 | air | patent surface 5 |
| 9 | 1.0993 | 0.2105 | 1.497 / 81.6 | element 6, patent surface 4 |
| 10 | -30.7899 | 0.0113 | air | patent surface 3 |
| 11 | 0.7076 | 0.6951 | 1.7725 / 49.6 | element 7, patent surface 2 |
| 12 | 0.3728 | 0.2422 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.2422 after the last surface: the paraxial focus is at 0.20604. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.46 gives an RMS wavefront error of 0.001
  waves on the axis, at the best focus, with the specimen at the printed working distance and the
  image at a finite distance. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to a field number of 30, but the table is scaled to
  a focal length of 1 and the patent does not print the real one.
