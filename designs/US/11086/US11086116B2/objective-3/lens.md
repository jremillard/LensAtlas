# Microscope objective, 15 elements, 4.5 mm, NA 1.4

- lens: US11086116B2/objective-3
- source: US11086116B2
- example: Objective 3
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- numerical_aperture: 1.4
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Microscope objective". It has 15
elements with spherical surfaces only. The focal length is 4.5 mm, the numerical aperture on the
side of the specimen 1.4. The printed magnification is 39.99. It is an immersion objective.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 12.6.
- Field: image heights up to 0.3313.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.5466 | 2 | 1.8629 / 24.8 | element 1, patent surface 25 |
| 2 | 14.6738 | 1.5268 | air | patent surface 24 |
| 3 | 9.122 | 3.1904 | 1.53947 / 74.7 | element 2, patent surface 23 |
| 4 | 42.8204 | 1.0802 | 1.82017 / 46.62 | element 3, patent surface 22 |
| 5 | 4.8061 | 4.5371 | air | patent surface 21 |
| 6 | -4.783 | 2.1485 | 1.61669 / 44.27 | element 4, patent surface 20 |
| 7 | 135.9473 | 4.5347 | 1.59732 / 67.74 | element 5, patent surface 19 |
| 8 | -7.8039 | 0.2365 | air | patent surface 18 |
| 9 | 387.156 | 6.0862 | 1.43986 / 94.66 | element 6, patent surface 17 |
| 10 | -7.7734 | 0.55 | 1.64132 / 42.41 | element 7, patent surface 16 |
| 11 | 48.8922 | 3.1086 | 1.57098 / 71.3 | element 8, patent surface 15 |
| 12 | -19.2828 | 0.2 | air | patent surface 14 |
| 13 | 19.3251 | 6.185 | 1.57098 / 71.3 | element 9, patent surface 13 |
| 14 | -15.4508 | 0.55 | 1.64132 / 42.41 | element 10, patent surface 12 |
| 15 | 14.1539 | 6.4782 | 1.43986 / 94.66 | element 11, patent surface 11 |
| 16 | -16.6134 | 0.125 | air | patent surface 10 |
| 17 | 9.268 | 3.0976 | 1.57098 / 71.3 | element 12, patent surface 9 |
| 18 | 16.567 | 0.125 | air | patent surface 8 |
| 19 | 5.1937 | 3.3311 | 1.82017 / 46.62 | element 13, patent surface 7 |
| 20 | 6.1045 | 0.2119 | air | patent surface 6 |
| 21 | 4.2803 | 2.7768 | 2.15859 / 17.8 | element 14, patent surface 5 |
| 22 | 1.4658 | 0.45 | 1.52458 / 59.84 | element 15, patent surface 4 |
| 23 | infinity | 0.1829 | 1.51793 / 41 | patent surface 3 |
| 24 | infinity | 0.17 | 1.52626 / 54.41 | patent surface 2 |
| 25 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.018 | printed | table or the text next to it |

## Printed but not compared

- Working distance 0.1829 and magnification 39.99: not a property of the lens alone, because it
  depends on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.4 gives an RMS wavefront error of 0.009
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints an image height of 13.25 and a magnification of 39.99, and the light is
  traced backwards here.
