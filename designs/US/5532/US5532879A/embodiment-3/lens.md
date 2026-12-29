# Microscope system, 9 elements, 1.6 mm, NA 0.13

- lens: US5532879A/embodiment-3
- source: US5532879A
- example: Embodiment 3
- type: microscope system
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.6
- numerical_aperture: 0.13
- wavelength_um: 0.5876
- reading: program

## Description

A microscope system by Nikon Corporation from the patent "Microscope objective lens". It has 9
elements with spherical surfaces only. The focal length is 1.6 mm, the numerical aperture on the
side of the specimen 0.13.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.416.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.622 | 0.05 | 1.61266 / 44.4 | element 1, patent surface 15 |
| 2 | infinity | 0.1 | 1.66755 / 42 | element 2, patent surface 14 |
| 3 | -0.982 | 0.16 | air | patent surface 13 |
| 4 | -6.97 | 0.04 | 1.7495 / 35.2 | element 3, patent surface 12 |
| 5 | 1.742 | 0.13 | 1.6172 / 54 | element 4, patent surface 11 |
| 6 | -1.03 | 2 | air | patent surface 10 |
| 7 | 0.746 | 0.05 | 1.72 / 50.2 | element 5, patent surface 9 |
| 8 | -5.997 | 0.004 | air | patent surface 8 |
| 9 | 0.243 | 0.1 | 1.60311 / 60.7 | element 6, patent surface 7 |
| 10 | infinity | 0.06 | 1.60342 / 38.1 | element 7, patent surface 6 |
| 11 | 0.268 | 0.03 | air | patent surface 5 |
| 12 | 0.84 | 0.03 | 1.68893 / 31.1 | element 8, patent surface 4 |
| 13 | 0.157 | 0.46 | air | patent surface 3 |
| 14 | 0.871 | 0.05 | 1.56384 / 60.7 | element 9, patent surface 2 |
| 15 | -0.46 | 0.4 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.6 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.4 after the last surface: the paraxial focus is at -0.044115. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.13 gives an RMS wavefront error of 0.003
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
