# Microscope objective, 11 elements, 3 mm, NA 0.7

- lens: US5739958A/embodiment-2
- source: US5739958A
- example: Embodiment 2
- type: microscope objective
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- numerical_aperture: 0.7
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective lens
system with correction ring". It has 11 elements with spherical surfaces only. The focal length is 3
mm, the numerical aperture on the side of the specimen 0.7. The printed magnification is 60.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.2.
- Field: image heights up to 0.1833.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.8895 | 2 | 1.84666 / 23.78 | element 1, patent surface 17 |
| 2 | -7.7796 | 0.9 | 1.6765 / 37.54 | element 2, patent surface 16 |
| 3 | 16.3696 | 10.567 | air | patent surface 15 |
| 4 | -3.156 | 3.1816 | 1.6134 / 43.84 | element 3, patent surface 14 |
| 5 | infinity | 5.6637 | 1.497 / 81.61 | element 4, patent surface 13 |
| 6 | -6.4644 | 0.2 | air | patent surface 12 |
| 7 | 50.7371 | 1.04 | 1.883 / 40.78 | element 5, patent surface 11 |
| 8 | 8.2659 | 3.5 | 1.43875 / 94.97 | element 6, patent surface 10 |
| 9 | -19.1216 | 0.8385 | air | patent surface 9 |
| 10 | 9.5328 | 4.5 | 1.43875 / 94.97 | element 7, patent surface 8 |
| 11 | -12.8924 | 0.8 | 1.57041 / 48.13 | element 8, patent surface 7 |
| 12 | 7.2265 | 4.5 | 1.43875 / 94.97 | element 9, patent surface 6 |
| 13 | -19.2425 | 0.9481 | air | patent surface 5 |
| 14 | 9.1673 | 2.8 | 1.497 / 81.61 | element 10, patent surface 4 |
| 15 | 61.9075 | 0.1016 | air | patent surface 3 |
| 16 | 5.9568 | 2 | 1.883 / 40.78 | element 11, patent surface 2 |
| 17 | 12.7415 | 3.559 | air | patent surface 1 |
| 18 | infinity | 1.2 | 1.52289 / 59.89 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.2 | mm | 0.051 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 60: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field number of 22 and a magnification of 60.
