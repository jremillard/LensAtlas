# Stereo microscope objective, 5 elements, 132.97 mm

- lens: US4640586A/embodiment-2
- source: US4640586A
- example: Embodiment 2
- type: stereo microscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 132.97
- wavelength_um: 0.5876
- reading: program

## Description

A stereo microscope objective by Olympus Optical Co., Ltd. from the patent "Objective for a
binocular stereomicroscope". It has 5 elements with spherical surfaces only. The focal length is
132.97 mm.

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
- Entrance pupil diameter 18.6.
- Field: image heights up to 21.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.551 | 5.9 | 1.641 / 56.9 | element 1, patent surface 9 |
| 2 | infinity | 5.5 | air | patent surface 8 |
| 3 | -49.086 | 6.5 | 1.71736 / 29.5 | element 2, patent surface 7 |
| 4 | -101 | 6 | 1.61293 / 37 | element 3, patent surface 6 |
| 5 | -50.883 | 0.3 | air | patent surface 5 |
| 6 | 305.702 | 5 | 1.60342 / 38 | element 4, patent surface 4 |
| 7 | 56.868 | 2.5 | air | patent surface 3 |
| 8 | 102.195 | 7 | 1.48749 / 70.2 | element 5, patent surface 2 |
| 9 | -147.202 | 118.41 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 132.97 | mm | 0.532 | printed | line after the table: f = 132.97 |
| bf | paraxial focus from the last surface of the table |  | 118.41 | mm | 0.474 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to this height. They are traced towards the
  specimen, as here.
- Aperture: it is 2 × focal length × numerical aperture, with the numerical aperture of 0.07 at the
  plots of the patent.
