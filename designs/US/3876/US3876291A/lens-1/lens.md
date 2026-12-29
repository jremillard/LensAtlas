# Microscope objective, 4 elements, 18.264 mm, NA 0.25

- lens: US3876291A/lens-1
- source: US3876291A
- example: Lens table 1 of the patent
- type: microscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.264
- numerical_aperture: 0.25
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by American Optical Corporation from the patent "Ten power microscope
objective". It has 4 elements with spherical surfaces only. The focal length is 18.264 mm, the
numerical aperture on the side of the specimen 0.25.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 9.132.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.72 | 3.5 | 1.51673 / 67.11 | element 1, patent surface 7 |
| 2 | -14.49 | 2 | 1.78446 / 25.75 | element 2, patent surface 6 |
| 3 | -54.142 | 10.796 | air | patent surface 5 |
| 4 | 36.657 | 3 | 1.78833 / 50.47 | element 3, patent surface 4 |
| 5 | -50.269 | 3.925 | air | patent surface 3 |
| 6 | 10.14 | 5 | 1.78833 / 50.47 | element 4, patent surface 2 |
| 7 | 7.807 | 6.11663 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.264 | mm | 0.0731 | printed | table or the text next to it |

## Printed but not compared

- Distance from the object plane to the first surface: 6.18.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the Abbe number of the glass with index 1.51673 as 67.11 in this table and as
  64.11 in another. 64.11 is the usual glass.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
