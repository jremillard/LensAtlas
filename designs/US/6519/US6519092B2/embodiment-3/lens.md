# Microscope objective, 16 elements, 2 mm, NA 1.65

- lens: US6519092B2/embodiment-3
- source: US6519092B2
- example: Embodiment 3
- type: microscope objective
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- numerical_aperture: 1.65
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Immersion microscope objective lens".
It has 16 elements with spherical surfaces only. The focal length is 2 mm, the numerical aperture on
the side of the specimen 1.65. The printed magnification is 100. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 6.6.
- Field: image heights up to 0.125.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.031 | 2.083 | 1.80518 / 25.46 | element 1, patent surface 24 |
| 2 | 25.968 | 6.144 | 1.8044 / 39.59 | element 2, patent surface 23 |
| 3 | 2.929 | 2.2 | air | patent surface 22 |
| 4 | -3.45 | 7.864 | 1.52682 / 51.35 | element 3, patent surface 21 |
| 5 | 50 | 4.808 | 1.49782 / 82.52 | element 4, patent surface 20 |
| 6 | -7.829 | 0.15 | air | patent surface 19 |
| 7 | -15.158 | 1 | 1.61266 / 44.41 | element 5, patent surface 18 |
| 8 | 19.332 | 6.3 | 1.43385 / 95.25 | element 6, patent surface 17 |
| 9 | -10.443 | 1.5 | 1.788 / 47.37 | element 7, patent surface 16 |
| 10 | -13.523 | 0.15 | air | patent surface 15 |
| 11 | 35.703 | 6.881 | 1.43385 / 95.25 | element 8, patent surface 14 |
| 12 | -12.121 | 1.1 | 1.61266 / 44.41 | element 9, patent surface 13 |
| 13 | -31.346 | 0.15 | air | patent surface 12 |
| 14 | 13.67 | 8.992 | 1.43385 / 95.25 | element 10, patent surface 11 |
| 15 | -15.899 | 1 | 1.61266 / 44.41 | element 11, patent surface 10 |
| 16 | 65.351 | 0.15 | air | patent surface 9 |
| 17 | 11.111 | 5.256 | 1.49782 / 82.52 | element 12, patent surface 8 |
| 18 | 447.839 | 1 | 1.52682 / 51.35 | element 13, patent surface 7 |
| 19 | 20.366 | 0.1 | air | patent surface 6 |
| 20 | 6.773 | 3.446 | 1.603 / 65.42 | element 14, patent surface 5 |
| 21 | 13.302 | 0.1 | air | patent surface 4 |
| 22 | 3.212 | 3.206 | 2.02204 / 29.06 | element 15, patent surface 3 |
| 23 | 1.113 | 0.6 | 1.80411 / 46.55 | element 16, patent surface 2 |
| 24 | infinity | 0.15 | 1.80914 / 16.11 | patent surface 1, immersion oil |
| 25 | infinity | 0.17 | 1.80411 / 46.55 | cover glass, to the specimen |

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
