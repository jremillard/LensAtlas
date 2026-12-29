# Microscope objective, 5 elements, 4.57 mm, NA 0.66

- lens: US3893751A/table-ii
- source: US3893751A
- example: Table II
- type: microscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.57
- numerical_aperture: 0.66
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by American Optical Corporation from the patent "40X Microscope objective".
It has 5 elements with spherical surfaces only. The focal length is 4.57 mm, the numerical aperture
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 6.0324.
- Field: image heights up to 0.3.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.689 | 3 | 1.52241 / 59.5 | element 1, patent surface 8 |
| 2 | -5.967 | 1.5 | 1.80784 / 40.74 | element 2, patent surface 7 |
| 3 | -52.497 | 4.965 | air | patent surface 6 |
| 4 | 7.338 | 3 | 1.69669 / 56.13 | element 3, patent surface 5 |
| 5 | -5.821 | 1.5 | 1.80491 / 25.42 | element 4, patent surface 4 |
| 6 | -18.867 | 0.214 | air | patent surface 3 |
| 7 | 3.343 | 3.5 | 1.78833 / 50.47 | element 5, patent surface 2 |
| 8 | 2.614 | 0.66538 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.57 | mm | 0.0183 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints an image field with the diameter 24 and a magnification of 40.
