# Microscope objective, 8 elements, 45 mm, NA 0.16

- lens: US11402618B2/embodiment-3
- source: US11402618B2
- example: Embodiment 3
- type: microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 45
- numerical_aperture: 0.16
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Microscope objective". It has 8
elements with spherical surfaces only. The focal length is 45 mm, the numerical aperture on the side
of the specimen 0.16. The printed magnification is 4.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 14.4.
- Field: image heights up to 3.312.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.5782 | 2.561 | 1.49846 / 81.54 | element 1, patent surface 15 |
| 2 | -298.0967 | 2.7071 | air | patent surface 14 |
| 3 | 14.2892 | 2.7047 | 1.43986 / 94.66 | element 2, patent surface 13 |
| 4 | -18.625 | 1 | 1.48769 / 71.8 | element 3, patent surface 12 |
| 5 | 26.1604 | 0.2 | air | patent surface 11 |
| 6 | 8.7004 | 2.5754 | 1.43986 / 94.66 | element 4, patent surface 10 |
| 7 | -525.6645 | 2.4838 | 1.77621 / 49.6 | element 5, patent surface 9 |
| 8 | 5.9627 | 3.2849 | air | patent surface 8 |
| 9 | -12.166 | 1.261 | 1.69979 / 55.53 | element 6, patent surface 7 |
| 10 | 7.9967 | 13.47 | 1.49846 / 81.54 | element 7, patent surface 6 |
| 11 | -19.2275 | 1 | air | patent surface 5 |
| 12 | 14.9766 | 2.4515 | 1.51825 / 64.14 | element 8, patent surface 4 |
| 13 | -49.7449 | 13.3561 | air | patent surface 3 |
| 14 | infinity | 0.17 | 1.52626 / 54.41 | patent surface 2 |
| 15 | infinity | 0.0031 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45 | mm | 0.18 | printed | table or the text next to it |

## Printed but not compared

- Working distance 13.3561 and magnification 4: not a property of the lens alone, because it depends
  on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.16 gives an RMS wavefront error of 0.008
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints an image height of 13.25 and a magnification of 4, and the light is
  traced backwards here.
