# Microscope objective, 6 elements, 71.962 mm, NA 0.08

- lens: US12493165B2/example-1
- source: US12493165B2
- example: Example 1
- type: microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 71.962
- numerical_aperture: 0.08
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Evident Corporation from the patent "Infinity-corrected microscope
objective". It has 6 elements with spherical surfaces only. The focal length is 71.962 mm, the
numerical aperture on the side of the specimen 0.08. The printed magnification is 2.5.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 11.514.
- Field: image heights up to 5.3.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.9734 | 3.033 | 1.497 / 81.54 | element 1, patent surface 11 |
| 2 | -100.508 | 0.25 | air | patent surface 10 |
| 3 | 11.8529 | 3 | 1.43875 / 94.66 | element 2, patent surface 9 |
| 4 | -30.8327 | 1.2 | 1.755 / 52.32 | element 3, patent surface 8 |
| 5 | 16.9117 | 9.869 | air | patent surface 7 |
| 6 | -9.2794 | 0.9 | 1.755 / 52.32 | element 4, patent surface 6 |
| 7 | 6.4679 | 2.093 | 1.43875 / 94.66 | element 5, patent surface 5 |
| 8 | -127.4825 | 13.657 | air | patent surface 4 |
| 9 | 28.8854 | 2.578 | 1.65412 / 39.68 | element 6, patent surface 3 |
| 10 | -28.8854 | 12.539 | air | patent surface 2 |
| 11 | infinity | 0.00753 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 71.962 | mm | 0.288 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 9 to 10 |  | 22.476 | mm | 0.18 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 3 to 8 |  | -6.898 | mm | 0.0552 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 1 to 2 |  | 21.721 | mm | 0.174 | printed | text or table, f3 or fG3 |

## Printed but not compared

- Working distance 12.539 and magnification 2.5: not a property of the lens alone, because it
  depends on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.08 gives an RMS wavefront error of 0.006
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints that an image height of 9.27 is 70% of the largest one, and a
  magnification of 2.5.
