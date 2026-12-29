# Microscope objective, 6 elements, 80 mm, NA 0.06

- lens: US12493165B2/example-2
- source: US12493165B2
- example: Example 2
- type: microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 80
- numerical_aperture: 0.06
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Evident Corporation from the patent "Infinity-corrected microscope
objective". It has 6 elements with spherical surfaces only. The focal length is 80 mm, the numerical
aperture on the side of the specimen 0.06. The printed magnification is 2.25.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 9.6.
- Field: image heights up to 5.889.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.4841 | 2.087 | 1.497 / 81.54 | element 1, patent surface 11 |
| 2 | -83.5544 | 0.25 | air | patent surface 10 |
| 3 | 15.4462 | 3 | 1.43875 / 94.66 | element 2, patent surface 9 |
| 4 | -37.7249 | 1.2 | 1.755 / 52.32 | element 3, patent surface 8 |
| 5 | 22.6363 | 17.12 | air | patent surface 7 |
| 6 | -10.1833 | 0.9 | 1.7725 / 49.6 | element 4, patent surface 6 |
| 7 | 7.4434 | 1.792 | 1.43875 / 94.66 | element 5, patent surface 5 |
| 8 | 77.8135 | 10.02 | air | patent surface 4 |
| 9 | 25.1944 | 3.042 | 1.65412 / 39.68 | element 6, patent surface 3 |
| 10 | -25.1944 | 11.609 | air | patent surface 2 |
| 11 | infinity | 0.00247 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 80 | mm | 0.32 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 9 to 10 |  | 19.729 | mm | 0.158 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 3 to 8 |  | -6.519 | mm | 0.0522 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 1 to 2 |  | 26.469 | mm | 0.212 | printed | text or table, f3 or fG3 |

## Printed but not compared

- Working distance 11.609 and magnification 2.25: not a property of the lens alone, because it
  depends on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.06 gives an RMS wavefront error of 0.002
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints that an image height of 9.27 is 70% of the largest one, and a
  magnification of 2.25.
