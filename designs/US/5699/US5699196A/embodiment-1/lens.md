# Microscope objective, 9 elements, 1 mm, NA 0.75

- lens: US5699196A/embodiment-1
- source: US5699196A
- example: Embodiment 1
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.75
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Microscope objective lens and
microscope". It has 9 elements with spherical surfaces only. The focal length is 1 mm, the numerical
aperture on the side of the specimen 0.75. The printed magnification is 40.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.5.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.7674 | 0.36 | 1.48749 / 70.4 | element 1, patent surface 16 |
| 2 | 2.1879 | 0.9513 | 1.53172 / 48.96 | element 2, patent surface 15 |
| 3 | -3.2047 | 6.0004 | air | patent surface 14 |
| 4 | 5.4989 | 0.3 | 1.60342 / 38.02 | element 3, patent surface 13 |
| 5 | 2.5108 | 1.1201 | 1.43425 / 95.02 | element 4, patent surface 12 |
| 6 | -2.248 | 0.3 | 1.68893 / 31.07 | element 5, patent surface 11 |
| 7 | -7.8889 | 0.046 | air | patent surface 10 |
| 8 | 5.8612 | 0.7226 | 1.49782 / 82.51 | element 6, patent surface 9 |
| 9 | -5.9502 | 0.315 | air | patent surface 8 |
| 10 | 1.3435 | 1.0953 | 1.43425 / 95.02 | element 7, patent surface 7 |
| 11 | -3.3217 | 0.2 | 1.51823 / 58.9 | element 8, patent surface 6 |
| 12 | 3.0257 | 0.036 | air | patent surface 5 |
| 13 | 0.672 | 0.6664 | 1.77072 / 50.21 | element 9, patent surface 4 |
| 14 | 0.4501 | 0.218 | air | patent surface 3 |
| 15 | infinity | 0.17 | 1.52216 / 58.8 | patent surface 2 |
| 16 | infinity | -0.08932 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table or the text next to it |

## Printed but not compared

- Magnification 40: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.75 gives an RMS wavefront error of 0.002
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 12.5, but the table is scaled
  to a focal length of 1 and the patent does not print the real one.
