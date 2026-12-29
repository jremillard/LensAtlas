# Microscope objective, 10 elements, 1.752 mm, NA 1.35

- lens: US3912378A/lens-2
- source: US3912378A
- example: Lens table 2 of the patent
- type: microscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.752
- numerical_aperture: 1.35
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Oil immersion apochromatic
microscope objective". It has 10 elements with spherical surfaces only. The focal length is 1.752
mm, the numerical aperture on the side of the specimen 1.35. The printed magnification is 100. It is
an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.7304.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.236 | 1.47 | 1.57501 / 41.49 | element 1, patent surface 15 |
| 2 | -7.881 | 0.98 | 1.45609 / 58.4 | element 2, patent surface 14 |
| 3 | 8.424 | 2.3 | 1.58875 / 51.18 | element 3, patent surface 13 |
| 4 | -6.375 | 0.6 | 1 | patent surface 12 |
| 5 | 6.267 | 0.5 | 1.6134 / 43.84 | element 4, patent surface 11 |
| 6 | 3.512 | 2.75 | 1.43387 / 95.2 | element 5, patent surface 10 |
| 7 | -4.535 | 0.5 | 1.6134 / 43.84 | element 6, patent surface 9 |
| 8 | 680.93 | 0.32 | 1 | patent surface 8 |
| 9 | 3.176 | 2.57 | 1.43389 / 95.2 | element 7, patent surface 7 |
| 10 | -4.695 | 0.51 | 1.589 / 48.61 | element 8, patent surface 6 |
| 11 | 150.1 | 0.13 | 1 | patent surface 5 |
| 12 | 1.503 | 1.01 | 1.48656 / 84.47 | element 9, patent surface 4 |
| 13 | 2.498 | 0.02 | 1 | patent surface 3 |
| 14 | 0.784 | 0.83 | 1.52542 / 64.55 | element 10, patent surface 2 |
| 15 | infinity | 0.1 | 1.51502 | patent surface 1, immersion oil |
| 16 | infinity | 0.17 | 1.523 / 58.7 | cover glass, index assumed, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.752 | mm | 0.00701 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.17 after the last surface: the paraxial focus is at 0.13806. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 100: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the cover glass is not printed next to the lens. 1.523 is the usual value. No
  expected value of the lens itself depends on it.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of this example have no label. Those of the first example have a field number of
  20.
