# Microscope objective, 7 elements, 1 mm, NA 0.16

- lens: US4227773A/embodiment-1
- source: US4227773A
- example: Embodiment 1
- type: microscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.16
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
microscopes". It has 7 elements with spherical surfaces only. The focal length is 1 mm, the
numerical aperture on the side of the specimen 0.16. The printed magnification is 4.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.32.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4933 | 0.0853 | 1.4925 / 81.9 | element 1, patent surface 11 |
| 2 | 4.869 | 0.0044 | air | patent surface 10 |
| 3 | 0.314 | 0.0721 | 1.63854 / 54.91 | element 2, patent surface 9 |
| 4 | 1.3149 | 0.1579 | 1.43389 / 95.15 | element 3, patent surface 8 |
| 5 | 20.3323 | 0.0223 | 1.72825 / 29.23 | element 4, patent surface 7 |
| 6 | 0.1602 | 0.144 | air | patent surface 6 |
| 7 | -0.1584 | 0.0235 | 1.53256 / 45.61 | element 5, patent surface 5 |
| 8 | 3.7731 | 0.1278 | 1.65844 / 51.33 | element 6, patent surface 4 |
| 9 | -0.2743 | 0.0044 | air | patent surface 3 |
| 10 | 1.1061 | 0.0814 | 1.4925 / 81.9 | element 7, patent surface 2 |
| 11 | -0.4823 | 0.7141 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.7141 after the last surface: the paraxial focus is at 0.46657. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 4: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.16 gives an RMS wavefront error of 0.001
  waves on the axis, at the best focus, with the specimen at the printed working distance and the
  image at a finite distance. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to a field number of 26.5, but the table is scaled
  to a focal length of 1 and the patent does not print the real one.
