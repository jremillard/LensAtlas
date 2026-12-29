# Microscope objective, 6 elements, 36 mm, NA 0.15

- lens: US12493165B2/example-3
- source: US12493165B2
- example: Example 3
- type: microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- numerical_aperture: 0.15
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Evident Corporation from the patent "Infinity-corrected microscope
objective". It has 6 elements with spherical surfaces only. The focal length is 36 mm, the numerical
aperture on the side of the specimen 0.15. The printed magnification is 5.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 10.8.
- Field: image heights up to 2.65.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.962 | 3.16 | 1.51823 / 58.9 | element 1, patent surface 11 |
| 2 | -102.0044 | 0.535 | air | patent surface 10 |
| 3 | 7.6813 | 3.133 | 1.43875 / 94.66 | element 2, patent surface 9 |
| 4 | -24.6954 | 1.5 | 1.804 / 46.53 | element 3, patent surface 8 |
| 5 | 5.5361 | 7.807 | air | patent surface 7 |
| 6 | -7.2915 | 4.66 | 1.6134 / 44.27 | element 4, patent surface 6 |
| 7 | 15.6126 | 5.707 | 1.43875 / 94.66 | element 5, patent surface 5 |
| 8 | -10.4061 | 0.2 | air | patent surface 4 |
| 9 | 36.1028 | 1.847 | 1.72916 / 54.68 | element 6, patent surface 3 |
| 10 | -25.0411 | 20.289 | air | patent surface 2 |
| 11 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 9 to 10 |  | 20.539 | mm | 0.164 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 3 to 8 |  | -10.046 | mm | 0.0804 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 1 to 2 |  | 17.683 | mm | 0.141 | printed | text or table, f3 or fG3 |

## Printed but not compared

- Working distance 20.289 and magnification 5: not a property of the lens alone, because it depends
  on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.15 gives an RMS wavefront error of 0.018
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints that an image height of 9.27 is 70% of the largest one, and a
  magnification of 5.
