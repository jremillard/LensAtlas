# Microscope objective, 7 elements, 74.718 mm, NA 0.08

- lens: US4027951A/example-ii
- source: US4027951A
- example: Example II
- type: microscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 74.718
- numerical_aperture: 0.08
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nippon Kogaku K.K. from the patent "Parfocal low-magnification microscope
objective lens systems". It has 7 elements with spherical surfaces only. The focal length is 74.718
mm, the numerical aperture on the side of the specimen 0.08. The printed magnification is 2.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 11.955.
- Field: image heights up to 4.5.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.584 | 3.3 | 1.50032 / 81.9 | element 1, patent surface 12 |
| 2 | -21 | 1.4 | 1.71736 / 29.5 | element 2, patent surface 11 |
| 3 | -70.1 | 0.3 | air | patent surface 10 |
| 4 | 16.559 | 3.5 | 1.58894 / 61.04 | element 3, patent surface 9 |
| 5 | 53.1 | 14.5 | air | patent surface 8 |
| 6 | 20.8 | 2 | 1.7495 / 35 | element 4, patent surface 7 |
| 7 | 7.956 | 4 | air | patent surface 6 |
| 8 | -4.62 | 0.8 | 1.51823 / 59 | element 5, patent surface 5 |
| 9 | 21.2 | 2.5 | 1.76182 / 26.5 | element 6, patent surface 4 |
| 10 | -18.1 | 10 | air | patent surface 3 |
| 11 | 95.5 | 2.5 | 1.65128 / 38.3 | element 7, patent surface 2 |
| 12 | -17 | 4 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 74.718 | mm | 0.299 | printed | table or the text next to it |

## Printed but not compared

- Distance of 4 after the last surface: the paraxial focus is at -33.361. The specimen of the patent
  need not be in the focal plane, because the image can be at a finite distance, and rays far from
  the axis can focus at another place.
- Magnification 2: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.08 gives an RMS wavefront error of 0.016
  waves on the axis, at the best focus, with the specimen at the printed working distance and the
  image at a finite distance. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 9, at a magnification of 2,
  and the light is traced backwards here.
