# Microscope objective, 12 elements, 1 mm, NA 0.7

- lens: US4588264A/embodiment-2
- source: US4588264A
- example: Embodiment 2
- type: microscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.7
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nippon Kogaku K. K. from the patent "Microscope objective lens". It has 12
elements with spherical surfaces only. The focal length is 1 mm, the numerical aperture on the side
of the specimen 0.7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.
- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.4.
- Field: image heights up to 0.0649.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2816 | 0.4336 | 1.78934 / 26.26 | element 1, patent surface 19 |
| 2 | -4.4631 | 0.336 | 1.713 / 53.97 | element 2, patent surface 18 |
| 3 | 1.576 | 2.2086 | air | patent surface 17 |
| 4 | -1.3344 | 0.3221 | 1.61266 / 44.4 | element 3, patent surface 16 |
| 5 | 5.3823 | 2.676 | 1.49782 / 82.28 | element 4, patent surface 15 |
| 6 | -2.4378 | 0.0146 | air | patent surface 14 |
| 7 | 11.5554 | 0.2036 | 1.74443 / 49.46 | element 5, patent surface 13 |
| 8 | 4.2575 | 1.6908 | 1.43388 / 95.57 | element 6, patent surface 12 |
| 9 | -3.2435 | 0.171 | 1.7459 / 43.12 | element 7, patent surface 11 |
| 10 | -6.2046 | 0.0086 | air | patent surface 10 |
| 11 | 5.0967 | 1.5581 | 1.43388 / 95.57 | element 8, patent surface 9 |
| 12 | -3.9457 | 0.2591 | 1.7495 / 35.19 | element 9, patent surface 8 |
| 13 | -12.479 | 0.0135 | air | patent surface 7 |
| 14 | 6.9326 | 0.6374 | 1.49782 / 82.28 | element 10, patent surface 6 |
| 15 | -28.1836 | 0.0144 | air | patent surface 5 |
| 16 | 3.773 | 0.6929 | 1.49782 / 82.28 | element 11, patent surface 4 |
| 17 | 20.3731 | 0.0144 | air | patent surface 3 |
| 18 | 1.9368 | 0.7072 | 1.52359 / 65.12 | element 12, patent surface 2 |
| 19 | 3.5289 | 1.84572 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Distance of 1.84572 after the last surface: the paraxial focus is at 1.8289. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.7 gives an RMS wavefront error of 0.086
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 13.5, at a magnification of
  60. The table is scaled to a focal length of 1. The patent does not print the real focal length.
  It follows as 3.468 from the 245 mm between specimen and image that the text gives for the plots.
  The height here is 13.5 divided by both.
