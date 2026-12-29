# Microscope objective, 10 elements, 10 mm, NA 0.75

- lens: US5920432A/embodiment-2
- source: US5920432A
- example: Embodiment 2
- type: microscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- numerical_aperture: 0.75
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Microscope objective lens". It has 10
elements with spherical surfaces only. The focal length is 10 mm, the numerical aperture on the side
of the specimen 0.75. The printed magnification is 20.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 15.
- Field: image heights up to 0.555.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.178 | 2.55 | 1.48749 / 70.41 | element 1, patent surface 15 |
| 2 | 22.032 | 4.75 | 1.57501 / 41.42 | element 2, patent surface 14 |
| 3 | -25.289 | 16.3 | air | patent surface 13 |
| 4 | infinity | 3.9 | 1.48563 / 85.2 | element 3, patent surface 12 |
| 5 | -20.659 | 1 | 1.57501 / 41.42 | element 4, patent surface 11 |
| 6 | 23.972 | 5.3 | 1.43388 / 95.57 | element 5, patent surface 10 |
| 7 | -34.552 | 0.2 | air | patent surface 9 |
| 8 | 21.475 | 7.1 | 1.43388 / 95.57 | element 6, patent surface 8 |
| 9 | -19.711 | 1 | 1.62044 / 38.35 | element 7, patent surface 7 |
| 10 | -160.96 | 1.85 | air | patent surface 6 |
| 11 | 16.144 | 4.5 | 1.48563 / 85.2 | element 8, patent surface 5 |
| 12 | 199.845 | 2.7 | air | patent surface 4 |
| 13 | 7.402 | 3.9 | 1.603 / 65.42 | element 9, patent surface 3 |
| 14 | 13.538 | 5 | 1.45847 / 67.72 | element 10, patent surface 2 |
| 15 | 5.827 | 1.427 | air | patent surface 1 |
| 16 | infinity | 0.17 | 1.52216 / 58.8 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 11.1, at a magnification of
  20, and the light is traced backwards here.
