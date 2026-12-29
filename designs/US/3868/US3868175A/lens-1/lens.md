# Microscope objective, 5 elements, 4.583 mm, NA 0.66

- lens: US3868175A/lens-1
- source: US3868175A
- example: Lens table 1 of the patent
- type: microscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.583
- numerical_aperture: 0.66
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by American Optical Corporation from the patent "FORTY POWER MICROSCOPE
OBJECTIVE". It has 5 elements with spherical surfaces only. The focal length is 4.583 mm, the
numerical aperture on the side of the specimen 0.66.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 6.0496.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.5 | 3 | 1.50129 / 56.39 | element 1, patent surface 8 |
| 2 | -6.29 | 1.5 | 1.78161 / 37.08 | element 2, patent surface 7 |
| 3 | -42.231 | 5.569 | air | patent surface 6 |
| 4 | 8.21 | 3 | 1.69669 / 56.13 | element 3, patent surface 5 |
| 5 | -5.889 | 1.5 | 1.78446 / 25.75 | element 4, patent surface 4 |
| 6 | -19.96 | 0.214 | air | patent surface 3 |
| 7 | 3.026 | 3.5 | 1.69669 / 56.13 | element 5, patent surface 2 |
| 8 | 2.821 | 0.65566 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.583 | mm | 0.0183 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
