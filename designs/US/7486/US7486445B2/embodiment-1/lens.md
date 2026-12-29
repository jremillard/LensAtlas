# Microscope objective, 14 elements, 3 mm, NA 1.4

- lens: US7486445B2/embodiment-1
- source: US7486445B2
- example: Embodiment 1
- type: microscope objective
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- numerical_aperture: 1.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Immersion type microscope objective".
It has 14 elements with spherical surfaces only. The focal length is 3 mm, the numerical aperture on
the side of the specimen 1.4. The printed magnification is 60. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.4.
- Field: image heights up to 0.1833.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.7632 | 3.0954 | 1.8 / 29.8 | element 1, patent surface 24 |
| 2 | 19.267 | 2.3235 | air | patent surface 23 |
| 3 | -306.4907 | 0.8 | 1.618 / 63.3 | element 2, patent surface 22 |
| 4 | 3.9504 | 2.3996 | air | patent surface 21 |
| 5 | -4.4583 | 2.7618 | 1.63797 / 42.4 | element 3, patent surface 20 |
| 6 | 23.8545 | 4.635 | 1.60298 / 65.4 | element 4, patent surface 19 |
| 7 | -7.4348 | 0.2 | air | patent surface 18 |
| 8 | -34.3563 | 1 | 1.63797 / 42.4 | element 5, patent surface 17 |
| 9 | 15.5126 | 3.6001 | 1.43873 / 95.2 | element 6, patent surface 16 |
| 10 | -15.4221 | 0.2 | air | patent surface 15 |
| 11 | 21.673 | 5.1029 | 1.43873 / 95.2 | element 7, patent surface 14 |
| 12 | -9.8562 | 1 | 1.63797 / 42.4 | element 8, patent surface 13 |
| 13 | -120.688 | 0.1998 | air | patent surface 12 |
| 14 | 12.8352 | 5.3364 | 1.43873 / 95.2 | element 9, patent surface 11 |
| 15 | -15.0118 | 1 | 1.61336 / 44.5 | element 10, patent surface 10 |
| 16 | 8.9524 | 6.4359 | 1.49692 / 81.5 | element 11, patent surface 9 |
| 17 | -17.1268 | 0.1983 | air | patent surface 8 |
| 18 | 7.3998 | 4.4792 | 1.56879 / 71.4 | element 12, patent surface 7 |
| 19 | 30.9403 | 0.12 | air | patent surface 6 |
| 20 | 3.1856 | 3.6211 | 1.88298 / 40.8 | element 13, patent surface 5 |
| 21 | 1.2824 | 0.53 | 1.5163 / 64.2 | element 14, patent surface 4 |
| 22 | infinity | 0.16 | 1.51483 / 41 | patent surface 3 |
| 23 | infinity | 0.17 | 1.52426 / 54.3 | patent surface 2 |
| 24 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | table or the text next to it |

## Printed but not compared

- Working distance 0.16 and magnification 60: not a property of the lens alone, because it depends
  on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.4 gives an RMS wavefront error of 0.002
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints a field number of 22 and a magnification of 60.
