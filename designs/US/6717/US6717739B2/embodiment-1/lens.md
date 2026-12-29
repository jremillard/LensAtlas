# Stereo microscope objective, 8 elements, 100 mm

- lens: US6717739B2/embodiment-1
- source: US6717739B2
- example: Embodiment 1
- type: stereo microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: program

## Description

A stereo microscope objective by Leica Microsystems (Schweiz) AG from the patent "Objective for
stereomicroscopes of the telescope type". It has 8 elements with spherical surfaces only. The focal
length is 100 mm.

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
- Aperture: an entrance pupil diameter of 56.18 at the strongest magnification.
- Half field: 10.76 degrees at the weakest magnification.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 240.91 | 28.09 | 1.497 / 81.6 | element 1, patent surface 13 |
| 2 | -425 | 14.33 | air | patent surface 12 |
| 3 | -103.47 | 10.36 | 1.61336 / 44.5 | element 2, patent surface 11 |
| 4 | 162.05 | 23.85 | 1.80518 / 25.4 | element 3, patent surface 10 |
| 5 | -1128.57 | 0.5 | air | patent surface 9 |
| 6 | 572.97 | 9.99 | 1.61336 / 44.5 | element 4, patent surface 8 |
| 7 | 119.86 | 52.31 | 1.497 / 81.6 | element 5, patent surface 7 |
| 8 | -137.39 | 0.25 | air | patent surface 6 |
| 9 | 145.47 | 9.99 | 1.80518 / 25.4 | element 6, patent surface 5 |
| 10 | 76.18 | 41.95 | 1.497 / 81.6 | element 7, patent surface 4 |
| 11 | -2181.33 | 1.25 | air | patent surface 3 |
| 12 | 65.47 | 48.69 | 1.497 / 81.6 | element 8, patent surface 2 |
| 13 | 291.92 | 42.15251 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: a stereo microscope has two such pupils side by side, 59.9 mm apart.
