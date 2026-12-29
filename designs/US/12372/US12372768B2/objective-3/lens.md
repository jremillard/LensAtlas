# Microscope objective, 11 elements, 8.997 mm, NA 0.65

- lens: US12372768B2/objective-3
- source: US12372768B2
- example: Objective 3
- type: microscope objective
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.997
- numerical_aperture: 0.65
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by Evident Corporation from the patent "Microscope objective". It has 11
elements with spherical surfaces only. The focal length is 8.997 mm, the numerical aperture on the
side of the specimen 0.65.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 11.696.
- Field: image heights up to 0.6625.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.4276 | 3.2353 | 1.81643 / 22.76 | element 1, patent surface 19 |
| 2 | 40.2859 | 1.1255 | 1.7434 / 32.33 | element 2, patent surface 18 |
| 3 | 6.3324 | 5.506 | air | patent surface 17 |
| 4 | -6.284 | 1.541 | 1.67717 / 38.26 | element 3, patent surface 16 |
| 5 | 36.3792 | 5.4442 | 1.6052 / 65.44 | element 4, patent surface 15 |
| 6 | -9.3665 | 0.2 | air | patent surface 14 |
| 7 | 53.6246 | 4.9398 | 1.43986 / 94.66 | element 5, patent surface 13 |
| 8 | -10.6634 | 1 | 1.62409 / 36.26 | element 6, patent surface 12 |
| 9 | 500 | 0.2007 | air | patent surface 11 |
| 10 | 20.1597 | 3.3187 | 1.57098 / 71.3 | element 7, patent surface 10 |
| 11 | -87.9055 | 0.2295 | air | patent surface 9 |
| 12 | 31.8199 | 1 | 1.64132 / 42.41 | element 8, patent surface 8 |
| 13 | 11.0138 | 5.457 | 1.43986 / 94.66 | element 9, patent surface 7 |
| 14 | -61.0527 | 1.3465 | air | patent surface 6 |
| 15 | 16.7783 | 2.7935 | 1.82017 / 46.62 | element 10, patent surface 5 |
| 16 | 59.6793 | 0.2237 | air | patent surface 4 |
| 17 | 12.167 | 8.4722 | 1.8976 / 37.13 | element 11, patent surface 3 |
| 18 | 10.2076 | 3.4661 | air | patent surface 2 |
| 19 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.997 | mm | 0.036 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 15 to 18 |  | 15.6389 | mm | 0.125 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 12 to 14 |  | 109.3313 | mm | 0.875 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 10 to 11 |  | 29.0448 | mm | 0.232 | printed | text or table, f3 or fG3 |
| fg4 | focal length of lens group 4 of the patent, surfaces 7 to 9 |  | -101.9587 | mm | 0.816 | printed | text or table, f4 or fG4 |
| fg5 | focal length of lens group 5 of the patent, surfaces 4 to 6 |  | -67.416 | mm | 0.539 | printed | text or table, f5 or fG5 |
| fg6 | focal length of lens group 6 of the patent, surfaces 1 to 3 |  | -128.6295 | mm | 1.03 | printed | text or table, f6 or fG6 |

## Printed but not compared

- Working distance 3.4661: not a property of the lens alone, because it depends on the tube length
  or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.65 gives an RMS wavefront error of 0.010
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints that an image height of 10.60 is 80% of the largest one. With its tube
  lens the magnification is 20.
