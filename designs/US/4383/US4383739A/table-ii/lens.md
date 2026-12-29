# Microscope objective, 5 elements, 2.9 mm, NA 0.8

- lens: US4383739A/table-ii
- source: US4383739A
- example: Table II
- type: microscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.9
- numerical_aperture: 0.8
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by C. Reichert Optische Werke, AG from the patent "Microscope objective". It
has 5 elements with spherical surfaces only. The focal length is 2.9 mm, the numerical aperture on
the side of the specimen 0.8.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.64.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.066 | 2.27 | 1.518 / 65.04 | element 1, patent surface 8 |
| 2 | -4.0782 | 1.65 | 1.689 / 31.17 | element 2, patent surface 7 |
| 3 | -26.497 | 0.82 | air | patent surface 6 |
| 4 | 3.1279 | 1.75 | 1.518 / 58.98 | element 3, patent surface 5 |
| 5 | -4.7635 | 1.3 | 1.699 / 30.06 | element 4, patent surface 4 |
| 6 | -41.075 | 0.24 | air | patent surface 3 |
| 7 | 1.3694 | 1.43 | 1.578 / 41.58 | element 5, patent surface 2 |
| 8 | 3.8123 | 0.35838 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9 | mm | 0.0116 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
