# Microscope objective, 8 elements, 2.09 mm, NA 0.9

- lens: US3822931A/lens-1
- source: US3822931A
- example: Lens table 1 of the patent
- type: microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.09
- numerical_aperture: 0.9
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "MICROSCOPE OBJECTIVE". It has 8
elements with spherical surfaces only. The focal length is 2.09 mm, the numerical aperture on the
side of the specimen 0.9. The printed magnification is 100.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.762.
- Field: image heights up to 0.09.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.802 | 5.05 | 1.486 / 81.8 | element 1, patent surface 14 |
| 2 | -8.619 | 7.96 | air | patent surface 13 |
| 3 | 19.9 | 1.65 | 1.434 / 95.2 | element 2, patent surface 12 |
| 4 | -19.9 | 0.12 | air | patent surface 11 |
| 5 | 6.56 | 2.35 | 1.434 / 95.2 | element 3, patent surface 10 |
| 6 | -9.253 | 0.64 | 1.834 / 37.2 | element 4, patent surface 9 |
| 7 | 10.054 | 1.93 | 1.434 / 95.2 | element 5, patent surface 8 |
| 8 | -14.054 | 0.12 | air | patent surface 7 |
| 9 | 5.67 | 1.6 | 1.434 / 95.2 | element 6, patent surface 6 |
| 10 | 24.87 | 0.1 | air | patent surface 5 |
| 11 | 2.978 | 1.28 | 1.486 / 81.8 | element 7, patent surface 4 |
| 12 | 4.661 | 0.07 | air | patent surface 3 |
| 13 | 1.608 | 1.89 | 1.516 / 64.2 | element 8, patent surface 2 |
| 14 | 1.262 | 0.492 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.09 | mm | 0.00836 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.492 after the last surface: the paraxial focus is at 0.4702. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 100: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled with a field number of 18, at a magnification of 100.
