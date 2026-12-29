# Microscope objective, 11 elements, 45 mm, NA 0.24

- lens: US11402618B2/embodiment-4
- source: US11402618B2
- example: Embodiment 4
- type: microscope objective
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 45
- numerical_aperture: 0.24
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Microscope objective". It has 11
elements with spherical surfaces only. The focal length is 45 mm, the numerical aperture on the side
of the specimen 0.24. The printed magnification is 4.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 21.6.
- Field: image heights up to 3.312.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.2175 | 4.0031 | 1.49846 / 81.54 | element 1, patent surface 19 |
| 2 | 76.6386 | 0.3 | air | patent surface 18 |
| 3 | 24.9437 | 3.4662 | 1.43986 / 94.66 | element 2, patent surface 17 |
| 4 | -85.3746 | 0.7 | 1.51825 / 64.14 | element 3, patent surface 16 |
| 5 | 28.6539 | 0.4 | air | patent surface 15 |
| 6 | 19.3353 | 3.4385 | 1.43986 / 94.66 | element 4, patent surface 14 |
| 7 | -48.9812 | 1.0902 | 1.48915 / 70.23 | element 5, patent surface 13 |
| 8 | 114.7877 | 0.5 | air | patent surface 12 |
| 9 | 9.8529 | 3.4328 | 1.43986 / 94.66 | element 6, patent surface 11 |
| 10 | -133.0254 | 2.8398 | 1.75844 / 52.32 | element 7, patent surface 10 |
| 11 | 6.2208 | 4.0752 | air | patent surface 9 |
| 12 | -7.3946 | 0.5 | 1.51825 / 64.14 | element 8, patent surface 8 |
| 13 | 7.6703 | 5.4593 | 1.43986 / 94.66 | element 9, patent surface 7 |
| 14 | -11.5699 | 4.1897 | air | patent surface 6 |
| 15 | 17.9676 | 2.6598 | 1.51825 / 64.14 | element 10, patent surface 5 |
| 16 | -24.9359 | 1 | 1.88815 / 40.76 | element 11, patent surface 4 |
| 17 | -21.7946 | 10.964 | air | patent surface 3 |
| 18 | infinity | 0.17 | 1.52626 / 54.41 | patent surface 2 |
| 19 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45 | mm | 0.18 | printed | table or the text next to it |

## Printed but not compared

- Working distance 10.964 and magnification 4: not a property of the lens alone, because it depends
  on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.24 gives an RMS wavefront error of 0.017
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints an image height of 13.25 and a magnification of 4, and the light is
  traced backwards here.
