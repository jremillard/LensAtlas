# Microscope objective, 15 elements, 45 mm, NA 0.4

- lens: US11002950B2/objective-3
- source: US11002950B2
- example: Objective 3
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 45
- numerical_aperture: 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Microscope objective". It has 15
elements with spherical surfaces only. The focal length is 45 mm, the numerical aperture on the side
of the specimen 0.4. The printed magnification is 4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 36.
- Field: image heights up to 3.75.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.0023 | 6.2995 | 1.75504 / 52.32 | element 1, patent surface 24 |
| 2 | -294.7101 | 2 | 1.63779 / 42.41 | element 2, patent surface 23 |
| 3 | 33.833 | 1.9344 | air | patent surface 22 |
| 4 | 47.6049 | 3.9049 | 1.75504 / 52.32 | element 3, patent surface 21 |
| 5 | 228.7538 | 2 | 1.63779 / 42.41 | element 4, patent surface 20 |
| 6 | 94.7933 | 0.1 | air | patent surface 19 |
| 7 | 49.9894 | 16.6885 | 1.73806 / 32.26 | element 5, patent surface 18 |
| 8 | -77.2046 | 7.1061 | 1.61344 / 44.27 | element 6, patent surface 17 |
| 9 | 20.7265 | 4.8884 | air | patent surface 16 |
| 10 | -32.3362 | 12 | 1.43876 / 94.93 | element 7, patent surface 15 |
| 11 | -20.616 | 0.8 | 1.63779 / 42.41 | element 8, patent surface 14 |
| 12 | 38.5172 | 10.4675 | 1.43876 / 94.93 | element 9, patent surface 13 |
| 13 | -46.0232 | 0.1 | air | patent surface 12 |
| 14 | 62.1359 | 12.8018 | 1.63779 / 42.41 | element 10, patent surface 11 |
| 15 | 66.4218 | 13.4741 | 1.43876 / 94.93 | element 11, patent surface 10 |
| 16 | -44.818 | 0.1 | air | patent surface 9 |
| 17 | 55.2747 | 4 | 1.51635 / 64.14 | element 12, patent surface 8 |
| 18 | 25.3911 | 15.7484 | 1.43876 / 94.93 | element 13, patent surface 7 |
| 19 | -90.581 | 0.1 | air | patent surface 6 |
| 20 | 42.3993 | 7 | 1.60303 / 65.44 | element 14, patent surface 5 |
| 21 | 144.2477 | 0.1 | air | patent surface 4 |
| 22 | 41.033 | 18.2948 | 1.75504 / 52.32 | element 15, patent surface 3 |
| 23 | 21.4448 | 9.9046 | air | patent surface 2 |
| 24 | infinity | 0.187 | 1.52103 / 56.02 | patent surface 1 |
| 25 | infinity | 0 | air | patent surface 0, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45 | mm | 0.18 | printed | table or the text next to it |

## Printed but not compared

- Working distance 9.9046 and magnification 4: not a property of the lens alone, because it depends
  on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.4 gives an RMS wavefront error of 0.001
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints a field number of 30 and a magnification of 4.
