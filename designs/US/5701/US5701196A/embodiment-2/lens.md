# Stereo microscope objective, 6 elements, 180 mm

- lens: US5701196A/embodiment-2
- source: US5701196A
- example: Embodiment 2
- type: stereo microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 180
- wavelength_um: 0.5876
- reading: program

## Description

A stereo microscope objective by Olympus Optical Co., Ltd from the patent "Stereomicroscope". It has
6 elements with spherical surfaces only. The focal length is 180 mm.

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
| 1 | -52.766 | 6.68 | 1.7555 / 25.1 | element 1, patent surface 10 |
| 2 | 125.044 | 5.45 | air | patent surface 9 |
| 3 | -184.475 | 7.08 | 1.883 / 40.8 | element 2, patent surface 8 |
| 4 | -63.174 | 0.2 | air | patent surface 7 |
| 5 | 113.078 | 14.64 | 1.816 / 46.6 | element 3, patent surface 6 |
| 6 | -82.517 | 5 | 1.84666 / 23.8 | element 4, patent surface 5 |
| 7 | -89.23 | 30.96 | air | patent surface 4 |
| 8 | -158.464 | 5 | 1.84666 / 23.8 | element 5, patent surface 3 |
| 9 | -81.559 | 5 | 1.51742 / 52.4 | element 6, patent surface 2 |
| 10 | 81.612 | 150 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 150 | mm | 0.6 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
