# Microscope objective, 9 elements, 18 mm, NA 0.4

- lens: US11067782B2/objective-6
- source: US11067782B2
- example: Objective 6
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18
- numerical_aperture: 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Microscope objective". It has 9
elements with spherical surfaces only. The focal length is 18 mm, the numerical aperture on the side
of the specimen 0.4.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 14.4.
- Field: image heights up to 1.1.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.183 | 3.9959 | 1.43875 / 94.66 | element 1, patent surface 16 |
| 2 | 229.4554 | 0.874 | air | patent surface 15 |
| 3 | 10.9548 | 4.4284 | 1.43875 / 94.66 | element 2, patent surface 14 |
| 4 | -46.0411 | 3.1779 | 1.51633 / 64.14 | element 3, patent surface 13 |
| 5 | 6.796 | 5.6166 | air | patent surface 12 |
| 6 | -9.024 | 5.0342 | 1.63775 / 42.41 | element 4, patent surface 11 |
| 7 | -20.5437 | 3.1612 | 1.43875 / 94.66 | element 5, patent surface 10 |
| 8 | -11.3777 | 3.2449 | air | patent surface 9 |
| 9 | 13.9039 | 4.6858 | 1.43875 / 94.66 | element 6, patent surface 8 |
| 10 | -40.5827 | 1.2675 | air | patent surface 7 |
| 11 | 16.2391 | 2.0818 | 1.43875 / 94.66 | element 7, patent surface 6 |
| 12 | 162.6052 | 0.2659 | air | patent surface 5 |
| 13 | 9.5985 | 3.535 | 1.43875 / 94.66 | element 8, patent surface 4 |
| 14 | -15.9876 | 4.6001 | 1.6134 / 44.27 | element 9, patent surface 3 |
| 15 | 7.4557 | 3.2111 | air | patent surface 2 |
| 16 | infinity | 0.17 | 1.52397 / 54.41 | patent surface 1 |
| 17 | infinity | 0 | air | patent surface 0, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18 | mm | 0.072 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.4 gives an RMS wavefront error of 0.002
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
