# Stereo microscope objective, 5 elements, 139.44 mm

- lens: US5701196A/embodiment-7
- source: US5701196A
- example: Embodiment 7
- type: stereo microscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 139.44
- wavelength_um: 0.5876
- reading: program

## Description

A stereo microscope objective by Olympus Optical Co., Ltd from the patent "Stereomicroscope". It has
5 elements with spherical surfaces only. The focal length is 139.44 mm.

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
- Aperture: not given. No expected value depends on it. Use F/8 for drawings.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -58.947 | 4.953 | 1.85026 / 32.28 | element 1, patent surface 8 |
| 2 | -33.227 | 4.9 | 1.72916 / 54.68 | element 2, patent surface 7 |
| 3 | 249.999 | 27.253 | air | patent surface 6 |
| 4 | 369.023 | 11.094 | 1.6968 / 55.52 | element 3, patent surface 5 |
| 5 | -43.977 | 5.8 | 1.84666 / 23.78 | element 4, patent surface 4 |
| 6 | -89.574 | 0.2 | air | patent surface 3 |
| 7 | 145.126 | 5.8 | 1.883 / 40.78 | element 5, patent surface 2 |
| 8 | 1396.503 | 215 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 139.443 | mm | 0.558 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 215 | mm | 0.86 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
