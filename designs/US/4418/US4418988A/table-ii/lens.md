# Microscope objective, 5 elements, 4.56 mm, NA 0.66

- lens: US4418988A/table-ii
- source: US4418988A
- example: Table II
- type: microscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.56
- numerical_aperture: 0.66
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Warner Lambert Technologies, Inc. from the patent "Microscope objective".
It has 5 elements with spherical surfaces only. The focal length is 4.56 mm, the numerical aperture
on the side of the specimen 0.66.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 6.0192.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.194 | 3.175 | 1.497 / 81.3 | element 1, patent surface 9 |
| 2 | -6.319 | 1 | 1.757 / 31.8 | element 2, patent surface 8 |
| 3 | 100.16 | 0.062 | air | patent surface 7 |
| 4 | 5.65 | 1.5 | 1.62 / 60.3 | element 3, patent surface 6 |
| 5 | 10.03 | 2.86 | air | patent surface 5 |
| 6 | 4.09 | 1.5 | 1.786 / 50 | element 4, patent surface 4 |
| 7 | 8.127 | 0.053 | air | patent surface 3 |
| 8 | 2.715 | 2.25 | 1.786 / 50 | element 5, patent surface 2 |
| 9 | 2.157 | 0.42184 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.56 | mm | 0.0182 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
