# Microscope objective, 10 elements, 8.997 mm, NA 0.8

- lens: US11199687B2/objective-3
- source: US11199687B2
- example: Objective 3
- type: microscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.997
- numerical_aperture: 0.8
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Dry objective". It has 10 elements
with spherical surfaces only. The focal length is 8.997 mm, the numerical aperture on the side of
the specimen 0.8. The printed magnification is 20.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 14.395.
- Field: image heights up to 0.6625.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.6108 | 3.2279 | 1.74341 / 32.26 | element 1, patent surface 18 |
| 2 | 18.1664 | 0.1901 | air | patent surface 17 |
| 3 | 10.608 | 2.4864 | 1.59143 / 61.14 | element 2, patent surface 16 |
| 4 | 6.058 | 5 | air | patent surface 15 |
| 5 | -8.5603 | 1.5 | 1.64132 / 42.41 | element 3, patent surface 14 |
| 6 | 13.7829 | 4.9015 | 1.43985 / 94.93 | element 4, patent surface 13 |
| 7 | -12.2969 | 0.2446 | air | patent surface 12 |
| 8 | 15.8537 | 5.1488 | 1.43985 / 94.93 | element 5, patent surface 11 |
| 9 | -13.8407 | 1.5 | 1.64132 / 42.41 | element 6, patent surface 10 |
| 10 | 13.8407 | 5.8149 | 1.43985 / 94.93 | element 7, patent surface 9 |
| 11 | -15.8841 | 4.7103 | air | patent surface 8 |
| 12 | 20.4865 | 3.9849 | 1.43985 / 94.93 | element 8, patent surface 7 |
| 13 | -26.9829 | 0.2502 | air | patent surface 6 |
| 14 | 7.1646 | 3.9975 | 1.49846 / 81.54 | element 9, patent surface 5 |
| 15 | 10.7156 | 0.2496 | air | patent surface 4 |
| 16 | 5.1068 | 4.8148 | 1.59446 / 68.3 | element 10, patent surface 3 |
| 17 | 3.2576 | 1.17 | air | patent surface 2 |
| 18 | infinity | 0.17 | 1.52626 / 54.41 | patent surface 1 |
| 19 | infinity | 0 | air | patent surface 0, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.997 | mm | 0.036 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 14 to 17 |  | 21.012 | mm | 0.168 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 8 to 13 |  | 18.939 | mm | 0.152 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 1 to 7 |  | -53.292 | mm | 0.426 | printed | text or table, f3 or fG3 |

## Printed but not compared

- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.8 gives an RMS wavefront error of 0.012
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 13.25, at a magnification of
  20, and the light is traced backwards here.
