# Stereo microscope objective, 5 elements, 141.64 mm

- lens: US5701196A/embodiment-9
- source: US5701196A
- example: Embodiment 9
- type: stereo microscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 141.64
- wavelength_um: 0.5876
- reading: program

## Description

A stereo microscope objective by Olympus Optical Co., Ltd from the patent "Stereomicroscope". It has
5 elements with spherical surfaces only. The focal length is 141.64 mm.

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
| 1 | -75.009 | 4.9 | 1.7859 / 44.18 | element 1, patent surface 8 |
| 2 | 57.244 | 4.9 | 1.84666 / 23.78 | element 2, patent surface 7 |
| 3 | 251.974 | 29.237 | air | patent surface 6 |
| 4 | 270.425 | 5.8 | 1.84666 / 23.78 | element 3, patent surface 5 |
| 5 | 80.46 | 9.163 | 1.618 / 63.38 | element 4, patent surface 4 |
| 6 | -127.419 | 0.2 | air | patent surface 3 |
| 7 | 124.091 | 5.8 | 1.72916 / 54.68 | element 5, patent surface 2 |
| 8 | -341.982 | 215 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 141.643 | mm | 0.567 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 215 | mm | 0.86 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
