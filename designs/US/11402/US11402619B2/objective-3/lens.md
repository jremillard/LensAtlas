# Microscope objective, 15 elements, 2.999 mm, NA 1.415

- lens: US11402619B2/objective-3
- source: US11402619B2
- example: Objective 3
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.999
- numerical_aperture: 1.415
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Immersion microscope objective". It
has 15 elements with spherical surfaces only. The focal length is 2.999 mm, the numerical aperture
on the side of the specimen 1.415. The printed magnification is 60.018. It is an immersion
objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.4872.
- Field: image heights up to 0.22.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.8414 | 3.8411 | 1.7434 / 32.33 | element 1, patent surface 25 |
| 2 | 145.3293 | 2.01 | air | patent surface 24 |
| 3 | -18.4288 | 0.9358 | 1.77621 / 49.6 | element 2, patent surface 23 |
| 4 | 4.4146 | 2.8479 | air | patent surface 22 |
| 5 | -3.3607 | 3.1274 | 1.83945 / 42.74 | element 3, patent surface 21 |
| 6 | -23.4041 | 3.2831 | 1.57098 / 71.3 | element 4, patent surface 20 |
| 7 | -6.4903 | 0.15 | air | patent surface 19 |
| 8 | -183.18 | 2.6566 | 1.57098 / 71.3 | element 5, patent surface 18 |
| 9 | -11.2219 | 0.15 | air | patent surface 17 |
| 10 | 64.1462 | 0.5 | 1.64132 / 42.41 | element 6, patent surface 16 |
| 11 | 7.69 | 6.9499 | 1.43986 / 94.66 | element 7, patent surface 15 |
| 12 | -9.6567 | 0.5 | 1.64132 / 42.41 | element 8, patent surface 14 |
| 13 | -35.8722 | 0.15 | air | patent surface 13 |
| 14 | 12.2707 | 5.8461 | 1.43986 / 94.66 | element 9, patent surface 12 |
| 15 | -14.7222 | 0.5 | 1.64132 / 42.41 | element 10, patent surface 11 |
| 16 | 11.834 | 4.5709 | 1.43986 / 94.66 | element 11, patent surface 10 |
| 17 | -40.7795 | 0.15 | air | patent surface 9 |
| 18 | 32.2528 | 3.3455 | 1.57098 / 71.3 | element 12, patent surface 8 |
| 19 | -19.5814 | 0.15 | air | patent surface 7 |
| 20 | 14.5548 | 1.6998 | 1.57098 / 71.3 | element 13, patent surface 6 |
| 21 | 40.9917 | 0.15 | air | patent surface 5 |
| 22 | 4.0219 | 5.2034 | 1.83945 / 42.74 | element 14, patent surface 4 |
| 23 | 1.288 | 0.5525 | 1.51825 / 64.14 | element 15, patent surface 3 |
| 24 | infinity | 0.1801 | 1.51793 / 41 | patent surface 2 |
| 25 | infinity | 0.17 | 1.52626 / 54.41 | patent surface 1 |
| 26 | infinity | 0 | air | patent surface 0, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.999 | mm | 0.012 | printed | table or the text next to it |

## Printed but not compared

- Magnification 60.018: not a property of the lens alone, because it depends on the tube length or
  tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.415 gives an RMS wavefront error of
  0.017 waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints that an object height of 0.13 is 0.6 of the largest one.
