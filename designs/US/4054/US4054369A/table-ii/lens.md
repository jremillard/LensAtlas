# Microscope objective, 5 elements, 18.275 mm, NA 0.25

- lens: US4054369A/table-ii
- source: US4054369A
- example: Table II
- type: microscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.275
- numerical_aperture: 0.25
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by American Optical Corporation from the patent "Four-component microscope
objective". It has 5 elements with spherical surfaces only. The focal length is 18.275 mm, the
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 9.1375.
- Field: image heights up to 1.2.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.522 | 3.5 | 1.56874 / 56.09 | element 1, patent surface 9 |
| 2 | -14.694 | 1.5 | 1.78444 / 26.07 | element 2, patent surface 8 |
| 3 | -520.45 | 12.171 | air | patent surface 7 |
| 4 | 27.46 | 2.5 | 1.65833 / 50.86 | element 3, patent surface 6 |
| 5 | -43.468 | 2.696 | air | patent surface 5 |
| 6 | 8.54 | 2.5 | 1.65833 / 50.86 | element 4, patent surface 4 |
| 7 | 59.053 | 1.622 | air | patent surface 3 |
| 8 | -71.456 | 1.5 | 1.54062 / 47.14 | element 5, patent surface 2 |
| 9 | 5.2 | 4.8088 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.275 | mm | 0.0731 | printed | text: B = 18.275 mm, the scale of the lens. The patent does not call it the focal length |

## Printed but not compared

- Distance from the object plane to the first surface: 4.94.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints an image field with the diameter 24 and a magnification of 10.
