# Microscope objective, 5 elements, 1 mm, NA 0.25

- lens: US4283123A/embodiment-3
- source: US4283123A
- example: Embodiment 3
- type: microscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.25
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective". It has 5
elements with spherical surfaces only. The focal length is 1 mm, the numerical aperture on the side
of the specimen 0.25. The printed magnification is 10.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.5.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.6401 | 0.1479 | 1.6425 / 58.37 | element 1, patent surface 10 |
| 2 | -2.5943 | 0.0043 | air | patent surface 9 |
| 3 | 0.4024 | 0.1696 | 1.62299 / 58.14 | element 2, patent surface 8 |
| 4 | 0.5729 | 0.0073 | air | patent surface 7 |
| 5 | infinity | 0.1537 | 1.80518 / 25.43 | element 3, patent surface 6 |
| 6 | 0.2118 | 0.4047 | air | patent surface 5 |
| 7 | -0.8743 | 0.1429 | 1.64 / 60.09 | element 4, patent surface 4 |
| 8 | -0.3908 | 0.0174 | air | patent surface 3 |
| 9 | 0.4784 | 0.0709 | 1.6968 / 56.51 | element 5, patent surface 2 |
| 10 | 3.2204 | 0.3967 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.3967 after the last surface: the paraxial focus is at 0.30295. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 10: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.25 gives an RMS wavefront error of 0.001
  waves on the axis, at the best focus, with the specimen at the printed working distance and the
  image at a finite distance. This is a check of the reading, not a printed value.
