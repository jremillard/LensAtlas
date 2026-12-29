# Microscope objective, 6 elements, 45 mm, NA 0.13

- lens: US12493165B2/example-4
- source: US12493165B2
- example: Example 4
- type: microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 45
- numerical_aperture: 0.13
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Evident Corporation from the patent "Infinity-corrected microscope
objective". It has 6 elements with spherical surfaces only. The focal length is 45 mm, the numerical
aperture on the side of the specimen 0.13. The printed magnification is 4.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 11.7.
- Field: image heights up to 3.312.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.3154 | 4.037 | 1.51823 / 58.9 | element 1, patent surface 11 |
| 2 | -85.5752 | 1.001 | air | patent surface 10 |
| 3 | 9.5667 | 2.564 | 1.43875 / 94.66 | element 2, patent surface 9 |
| 4 | -29.1238 | 3.224 | 1.804 / 46.53 | element 3, patent surface 8 |
| 5 | 7.376 | 12.552 | air | patent surface 7 |
| 6 | -8.0645 | 3.331 | 1.57501 / 41.5 | element 4, patent surface 6 |
| 7 | 17.3049 | 5.159 | 1.43875 / 94.66 | element 5, patent surface 5 |
| 8 | -11.8701 | 0.3 | air | patent surface 4 |
| 9 | 66.3467 | 1.533 | 1.883 / 40.76 | element 6, patent surface 3 |
| 10 | -26.3865 | 16.31 | air | patent surface 2 |
| 11 | infinity | -0.00738 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45 | mm | 0.18 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 9 to 10 |  | 21.547 | mm | 0.172 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 3 to 8 |  | -11.001 | mm | 0.088 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 1 to 2 |  | 21.071 | mm | 0.169 | printed | text or table, f3 or fG3 |

## Printed but not compared

- Working distance 16.31 and magnification 4: not a property of the lens alone, because it depends
  on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.13 gives an RMS wavefront error of 0.022
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints that an image height of 9.27 is 70% of the largest one, and a
  magnification of 4.
