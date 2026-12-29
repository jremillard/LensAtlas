# Stereo microscope objective, 6 elements, 120 mm

- lens: US5701196A/embodiment-5
- source: US5701196A
- example: Embodiment 5
- type: stereo microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 120
- wavelength_um: 0.5876
- reading: program

## Description

A stereo microscope objective by Olympus Optical Co., Ltd from the patent "Stereomicroscope". It has
6 elements with spherical surfaces only. The focal length is 120 mm.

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
| 1 | -76.104 | 5 | 1.883 / 40.8 | element 1, patent surface 10 |
| 2 | 89.676 | 5 | 1.84666 / 23.8 | element 2, patent surface 9 |
| 3 | 470.214 | 30 | air | patent surface 8 |
| 4 | 528.415 | 9.15 | 1.883 / 40.8 | element 3, patent surface 7 |
| 5 | -129.011 | 1 | air | patent surface 6 |
| 6 | 93.496 | 5 | 1.84666 / 23.8 | element 4, patent surface 5 |
| 7 | 54.238 | 18.14 | 1.55232 / 63.7 | element 5, patent surface 4 |
| 8 | 25734.747 | 1 | air | patent surface 3 |
| 9 | 66.231 | 15.71 | 1.7725 / 49.6 | element 6, patent surface 2 |
| 10 | 72.695 | 150 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 120 | mm | 0.48 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 150 | mm | 0.6 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
