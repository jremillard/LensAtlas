# Microscope objective, 11 elements, 1.8239 mm, NA 0.9

- lens: US4261654A/table-ii
- source: US4261654A
- example: Table II
- type: microscope objective
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8239
- numerical_aperture: 0.9
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by American Optical Corporation from the patent "Air gap type microscope
objective". It has 11 elements with spherical surfaces only. The focal length is 1.8239 mm, the
numerical aperture on the side of the specimen 0.9.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.2831.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.867 | 2 | 1.622896 / 58.13 | element 1, patent surface 17 |
| 2 | 3.79 | 4 | 1.784443 / 26.21 | element 2, patent surface 16 |
| 3 | 5 | 1.37 | air | patent surface 15 |
| 4 | -11.9 | 3.3 | 1.723254 / 37.94 | element 3, patent surface 14 |
| 5 | -4.6 | 1 | 1.698749 / 30.06 | element 4, patent surface 13 |
| 6 | -7.19 | 0.1 | air | patent surface 12 |
| 7 | 5.94 | 3.5 | 1.433843 / 95.6 | element 5, patent surface 11 |
| 8 | -3.92 | 1 | 1.781607 / 37.08 | element 6, patent surface 10 |
| 9 | 115.2 | 0.98 | air | patent surface 9 |
| 10 | 11.295 | 4 | 1.433843 / 95.6 | element 7, patent surface 8 |
| 11 | -3.79 | 1.1 | 1.761555 / 27.1 | element 8, patent surface 7 |
| 12 | -5.187 | 0.3 | air | patent surface 6 |
| 13 | 4.515 | 3.34 | 1.433843 / 95.6 | element 9, patent surface 5 |
| 14 | -4.73 | 0.55 | 1.607286 / 56.65 | element 10, patent surface 4 |
| 15 | 153.375 | 0.05 | air | patent surface 3 |
| 16 | 1.693 | 1.81 | 1.781607 / 37.08 | element 11, patent surface 2 |
| 17 | 1.659 | 0.48953 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.82395 | mm | 0.0073 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
