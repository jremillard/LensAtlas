# Microscope objective, 15 elements, 2 mm, NA 1.4

- lens: US6519092B2/embodiment-2
- source: US6519092B2
- example: Embodiment 2
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- numerical_aperture: 1.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Immersion microscope objective lens".
It has 15 elements with spherical surfaces only. The focal length is 2 mm, the numerical aperture on
the side of the specimen 1.4. The printed magnification is 100. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.6.
- Field: image heights up to 0.125.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.351 | 1 | 1.77279 / 49.45 | element 1, patent surface 22 |
| 2 | 7.822 | 3 | 1.80518 / 25.46 | element 2, patent surface 21 |
| 3 | -7.657 | 1 | 1.77279 / 49.45 | element 3, patent surface 20 |
| 4 | 115.034 | 13.659 | air | patent surface 19 |
| 5 | -20.929 | 1.5 | 1.67163 / 38.8 | element 4, patent surface 18 |
| 6 | 24.314 | 5.74 | 1.43385 / 95.25 | element 5, patent surface 17 |
| 7 | -9.019 | 1.5 | 1.7495 / 35.19 | element 6, patent surface 16 |
| 8 | -13.722 | 0.2 | air | patent surface 15 |
| 9 | 28.918 | 7.597 | 1.43385 / 95.25 | element 7, patent surface 14 |
| 10 | -11.981 | 1 | 1.61266 / 44.41 | element 8, patent surface 13 |
| 11 | -25.434 | 0.2 | air | patent surface 12 |
| 12 | 16.862 | 8.227 | 1.43385 / 95.25 | element 9, patent surface 11 |
| 13 | -18.68 | 1 | 1.60342 / 38.03 | element 10, patent surface 10 |
| 14 | 151.459 | 0.2 | air | patent surface 9 |
| 15 | 12.157 | 7.77 | 1.49782 / 82.52 | element 11, patent surface 8 |
| 16 | -20.752 | 1 | 1.52682 / 51.35 | element 12, patent surface 7 |
| 17 | 28.872 | 0.15 | air | patent surface 6 |
| 18 | 6.818 | 3.261 | 1.603 / 65.42 | element 13, patent surface 5 |
| 19 | 12.476 | 0.1 | air | patent surface 4 |
| 20 | 3.32 | 3.3 | 2.0224 / 29.06 | element 14, patent surface 3 |
| 21 | 1.113 | 0.6 | 1.51823 / 58.9 | element 15, patent surface 2 |
| 22 | infinity | 0.15 | 1.51536 / 41.36 | patent surface 1, immersion oil |
| 23 | infinity | 0.17 | 1.52216 / 58.8 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.051 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 100: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field number of 25 and a magnification of 100.
