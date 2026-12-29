# Microscope objective, 14 elements, 17.973 mm, NA 0.6

- lens: US10330908B2/objective-1
- source: US10330908B2
- example: Objective 1
- type: microscope objective
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.973
- numerical_aperture: 0.6
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Immersion objective". It has 14
elements with spherical surfaces only. The focal length is 17.973 mm, the numerical aperture on the
side of the specimen 0.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.
- The focal length of a lens group that ends inside glass is 1 / power, as in the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 21.568.
- Field: image heights up to 1.1.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.5431 | 6.47 | 1.88306 / 40.76 | element 1, patent surface 23 |
| 2 | 76.7834 | 7.688 | 1.48751 / 70.23 | element 2, patent surface 22 |
| 3 | 17.7931 | 3.305 | air | patent surface 21 |
| 4 | -50.6036 | 2 | 1.49702 / 81.54 | element 3, patent surface 20 |
| 5 | 14.1712 | 5.663 | air | patent surface 19 |
| 6 | -12.9252 | 2.3 | 1.73806 / 32.26 | element 4, patent surface 18 |
| 7 | -33.8972 | 9.626 | 1.83486 / 42.73 | element 5, patent surface 17 |
| 8 | -22.1524 | 0.625 | air | patent surface 16 |
| 9 | 32.8164 | 3.65 | 1.63779 / 42.41 | element 6, patent surface 15 |
| 10 | 23.0178 | 9.876 | 1.49702 / 81.54 | element 7, patent surface 14 |
| 11 | -38.097 | 0.3 | air | patent surface 13 |
| 12 | -2466.6626 | 3.4 | 1.63779 / 42.41 | element 8, patent surface 12 |
| 13 | 22.0851 | 11.109 | 1.43876 / 94.93 | element 9, patent surface 11 |
| 14 | -20.5768 | 3.5 | 1.63779 / 42.41 | element 10, patent surface 10 |
| 15 | -195.3339 | 0.3 | air | patent surface 9 |
| 16 | 36.9284 | 3.75 | 1.63779 / 42.41 | element 11, patent surface 8 |
| 17 | 20.9961 | 6.8 | 1.49702 / 81.54 | element 12, patent surface 7 |
| 18 | 433.328 | 0.5 | air | patent surface 6 |
| 19 | 65.9654 | 2.654 | 1.75504 / 52.32 | element 13, patent surface 5 |
| 20 | infinity | 0.5 | air | patent surface 4 |
| 21 | 26.0918 | 12.912 | 1.88306 / 40.76 | element 14, patent surface 3 |
| 22 | infinity | 19.999 | 1.55003 / 49.5 | patent surface 2 |
| 23 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.973 | mm | 0.0719 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 16 to 21 |  | 20.217 | mm | 0.162 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 1 to 15 |  | -161.128 | mm | 1.29 | printed | text or table, f2 or fG2 |

## Printed but not compared

- Working distance 19.999: not a property of the lens alone, because it depends on the tube length
  or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.6 gives an RMS wavefront error of 0.008
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
