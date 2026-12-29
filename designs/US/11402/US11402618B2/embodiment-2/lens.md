# Microscope objective, 8 elements, 45 mm, NA 0.16

- lens: US11402618B2/embodiment-2
- source: US11402618B2
- example: Embodiment 2
- type: microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 45
- numerical_aperture: 0.16
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Microscope objective". It has 8
elements with spherical surfaces only. The focal length is 45 mm, the numerical aperture on the side
of the specimen 0.16. The printed magnification is 4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.
- The focal length of a lens group that ends inside glass is 1 / power, as in the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 14.4.
- Field: image heights up to 3.312.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.6097 | 2.9823 | 1.49846 / 81.54 | element 1, patent surface 15 |
| 2 | 200.8748 | 0.2014 | air | patent surface 14 |
| 3 | 21.792 | 3.5088 | 1.53947 / 74.7 | element 2, patent surface 13 |
| 4 | -23.1614 | 1.2008 | 1.48915 / 70.23 | element 3, patent surface 12 |
| 5 | 23.0739 | 0.8301 | air | patent surface 11 |
| 6 | 8.8717 | 2.643 | 1.43985 / 94.93 | element 4, patent surface 10 |
| 7 | -20.7121 | 2.5618 | 1.65141 / 53.02 | element 5, patent surface 9 |
| 8 | 5.7921 | 1.8251 | air | patent surface 8 |
| 9 | -9.4125 | 1.3352 | 1.69979 / 55.53 | element 6, patent surface 7 |
| 10 | 23.1155 | 3.2518 | 1.49846 / 81.54 | element 7, patent surface 6 |
| 11 | -10.4868 | 9.5453 | air | patent surface 5 |
| 12 | 13.5456 | 3.6835 | 1.50738 / 59.67 | element 8, patent surface 4 |
| 13 | infinity | 13.8354 | air | patent surface 3 |
| 14 | infinity | 0.17 | 1.52626 / 54.41 | patent surface 2 |
| 15 | infinity | 0.00345 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45 | mm | 0.18 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 9 to 12 |  | 32.67 | mm | 0.261 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 1 to 8 |  | 46.24 | mm | 0.37 | printed | text or table, f2 or fG2 |

## Printed but not compared

- Working distance 13.8354 and magnification 4: not a property of the lens alone, because it depends
  on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.16 gives an RMS wavefront error of 0.009
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints an image height of 13.25 and a magnification of 4, and the light is
  traced backwards here.
