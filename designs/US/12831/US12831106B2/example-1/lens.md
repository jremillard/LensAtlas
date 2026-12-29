# Microscope objective, 7 elements, 100 mm, NA 0.1

- lens: US12831106B2/example-1
- source: US12831106B2
- example: Example 1
- type: microscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- numerical_aperture: 0.1
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by NIKON CORPORATION from the patent "Microscope objective lens, microscope
optical system, and microscope apparatus". It has 7 elements with spherical surfaces only. The focal
length is 100 mm, the numerical aperture on the side of the specimen 0.1. The printed magnification
is 2.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 20.
- Field: image heights up to 6.25.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.298 | 5.026 | 1.456 / 91.37 | element 1, patent surface 14 |
| 2 | -187.183 | 0.298 | air | patent surface 13 |
| 3 | 20.552 | 3.73 | 1.43425 / 94.77 | element 2, patent surface 12 |
| 4 | -55.78 | 1 | 1.834 / 37.18 | element 3, patent surface 11 |
| 5 | 796.845 | 3.971 | air | patent surface 10 |
| 6 | -76.703 | 1.646 | 1.66382 / 27.35 | element 4, patent surface 9 |
| 7 | -22.327 | 1 | 1.788 / 47.35 | element 5, patent surface 8 |
| 8 | 26.025 | 19.399 | air | patent surface 7 |
| 9 | -8.657 | 1 | 1.6516 / 58.62 | element 6, patent surface 6 |
| 10 | -23.922 | 15.409 | air | patent surface 5 |
| 11 | 53.74 | 2.661 | 1.673 / 38.26 | element 7, patent surface 4 |
| 12 | -31.936 | 9.09 | air | patent surface 3 |
| 13 | infinity | 0.17 | 1.52216 / 58.8 | patent surface 2 |
| 14 | infinity | -0.08724 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table or the text next to it |

## Printed but not compared

- Working distance 9.09 and magnification 2: not a property of the lens alone, because it depends on
  the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.1 gives an RMS wavefront error of 0.004
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 12.5, at a magnification of
  2, and the light is traced backwards here.
