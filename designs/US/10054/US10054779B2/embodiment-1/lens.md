# Microscope objective, 10 elements, 27.979 mm, NA 0.4

- lens: US10054779B2/embodiment-1
- source: US10054779B2
- example: Embodiment 1
- type: microscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.979
- numerical_aperture: 0.4
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by Carl Zeiss Microscopy GmbH from the patent "Apochromatic microscope
objective". It has 10 elements with spherical surfaces only. The focal length is 27.979 mm, the
numerical aperture on the side of the specimen 0.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 22.383.
- Field: image heights up to 2.2.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.171 | 2 | 1.75844 / 52.08 | element 1, patent surface 16 |
| 2 | 10.82 | 7 | 1.48794 / 84.07 | element 2, patent surface 15 |
| 3 | 73.918 | 3.3 | air | patent surface 14 |
| 4 | -21.287 | 12.52 | 1.43985 / 94.49 | element 3, patent surface 13 |
| 5 | -11.713 | 2.47 | 1.71616 / 53.61 | element 4, patent surface 12 |
| 6 | -16.078 | 0.1 | air | patent surface 11 |
| 7 | 24.234 | 2.5 | 1.75844 / 52.08 | element 5, patent surface 10 |
| 8 | 13.82 | 10.4 | 1.43985 / 94.49 | element 6, patent surface 9 |
| 9 | -17.911 | 2.02 | air | patent surface 8 |
| 10 | -15.962 | 3.2 | 1.72539 / 34.47 | element 7, patent surface 7 |
| 11 | -10.984 | 2.7 | 1.62033 / 63.1 | element 8, patent surface 6 |
| 12 | 17.277 | 0.92 | air | patent surface 5 |
| 13 | 22.386 | 3.96 | 1.59446 / 68 | element 9, patent surface 4 |
| 14 | -38.68 | 1.507 | air | patent surface 3 |
| 15 | 10.745 | 7.97 | 1.88815 / 40.52 | element 10, patent surface 2 |
| 16 | 7.717 | 5.95601 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.979 | mm | 0.112 | printed | printed magnification 5.88, with the tube lens of this patent, f = 164.52 mm from its table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints an object field of 4.4.
