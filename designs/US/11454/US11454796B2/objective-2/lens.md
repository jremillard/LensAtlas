# Microscope objective, 17 elements, 1.8 mm, NA 1.44

- lens: US11454796B2/objective-2
- source: US11454796B2
- example: Objective 2
- type: microscope objective
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- numerical_aperture: 1.44
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Immersion microscope objective". It
has 17 elements with spherical surfaces only. The focal length is 1.8 mm, the numerical aperture on
the side of the specimen 1.44. The printed magnification is 100. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.184.
- Field: image heights up to 0.1325.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.9548 | 4.4781 | 1.7434 / 32.33 | element 1, patent surface 28 |
| 2 | 43.9483 | 1 | 1.52033 / 58.9 | element 2, patent surface 27 |
| 3 | 4.7878 | 1.1 | air | patent surface 26 |
| 4 | -15.3287 | 1 | 1.75844 / 52.32 | element 3, patent surface 25 |
| 5 | 3.5983 | 1.6837 | air | patent surface 24 |
| 6 | -2.0873 | 1 | 1.64132 / 42.41 | element 4, patent surface 23 |
| 7 | 8.042 | 5.3744 | 1.57098 / 71.3 | element 5, patent surface 22 |
| 8 | -4.948 | 0.108 | air | patent surface 21 |
| 9 | 19.9374 | 1 | 1.75844 / 52.32 | element 6, patent surface 20 |
| 10 | 7.0959 | 3.6384 | 1.43986 / 94.66 | element 7, patent surface 19 |
| 11 | -12.1123 | 0.1977 | air | patent surface 18 |
| 12 | 11.5391 | 1.1 | 1.75844 / 52.32 | element 8, patent surface 17 |
| 13 | 5.9242 | 5.3168 | 1.43986 / 94.66 | element 9, patent surface 16 |
| 14 | -9.956 | 1.2 | 1.75844 / 52.32 | element 10, patent surface 15 |
| 15 | -55.7363 | 0.15 | air | patent surface 14 |
| 16 | 11.4557 | 4.1771 | 1.43986 / 94.66 | element 11, patent surface 13 |
| 17 | -15.7843 | 1.3 | 1.64132 / 42.41 | element 12, patent surface 12 |
| 18 | 10.7275 | 4.7064 | 1.43986 / 94.66 | element 13, patent surface 11 |
| 19 | -10.343 | 0.15 | air | patent surface 10 |
| 20 | 132.2308 | 2.1385 | 1.43986 / 94.66 | element 14, patent surface 9 |
| 21 | -18.9408 | 0.15 | air | patent surface 8 |
| 22 | 14.2853 | 2.9932 | 1.57098 / 71.3 | element 15, patent surface 7 |
| 23 | -78.8278 | 0.15 | air | patent surface 6 |
| 24 | 2.656 | 3.0065 | 1.80811 / 46.53 | element 16, patent surface 5 |
| 25 | 2.6086 | 0.55 | 1.51825 / 64.14 | element 17, patent surface 4 |
| 26 | infinity | 0.15 | 1.51793 / 41 | patent surface 3 |
| 27 | infinity | 0.17 | 1.52626 / 54.41 | patent surface 2 |
| 28 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 24 to 25 |  | 4.0104 | mm | 0.0321 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 9 to 23 |  | 12.6354 | mm | 0.101 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 6 to 8 |  | -18.1031 | mm | 0.145 | printed | text or table, f3 or fG3 |
| fg4 | focal length of lens group 4 of the patent, surfaces 1 to 5 |  | -12.4803 | mm | 0.0998 | printed | text or table, f4 or fG4 |

## Printed but not compared

- Magnification 100: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.44 gives an RMS wavefront error of 0.009
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
