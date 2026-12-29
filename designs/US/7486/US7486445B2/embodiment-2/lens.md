# Microscope objective, 14 elements, 3 mm, NA 1.4

- lens: US7486445B2/embodiment-2
- source: US7486445B2
- example: Embodiment 2
- type: microscope objective
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- numerical_aperture: 1.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Immersion type microscope objective".
It has 14 elements with spherical surfaces only. The focal length is 3 mm, the numerical aperture on
the side of the specimen 1.4. The printed magnification is 60. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.4.
- Field: image heights up to 0.1833.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.8041 | 2.9073 | 1.8 / 29.8 | element 1, patent surface 24 |
| 2 | 18.8036 | 4.2261 | air | patent surface 23 |
| 3 | infinity | 0.8 | 1.48745 / 70.3 | element 2, patent surface 22 |
| 4 | 3.5269 | 2.4 | air | patent surface 21 |
| 5 | -4.0409 | 1.7678 | 1.63797 / 42.4 | element 3, patent surface 20 |
| 6 | 9.0871 | 4.6876 | 1.60298 / 65.4 | element 4, patent surface 19 |
| 7 | -6.7126 | 0.1996 | air | patent surface 18 |
| 8 | -30.3754 | 1 | 1.63797 / 42.4 | element 5, patent surface 17 |
| 9 | 13.4308 | 3.4902 | 1.43873 / 95.2 | element 6, patent surface 16 |
| 10 | -13.0273 | 0.2 | air | patent surface 15 |
| 11 | 29.3071 | 3.9412 | 1.43873 / 95.2 | element 7, patent surface 14 |
| 12 | -9.2538 | 1 | 1.63797 / 42.4 | element 8, patent surface 13 |
| 13 | -58.7464 | 0.2004 | air | patent surface 12 |
| 14 | 13.7643 | 4.1918 | 1.43873 / 95.2 | element 9, patent surface 11 |
| 15 | -18.1665 | 1 | 1.61336 / 44.5 | element 10, patent surface 10 |
| 16 | 8.5793 | 6.8055 | 1.49692 / 81.5 | element 11, patent surface 9 |
| 17 | -16.9794 | 0.1983 | air | patent surface 8 |
| 18 | 8.4959 | 4.716 | 1.49692 / 81.5 | element 12, patent surface 7 |
| 19 | -77.8515 | 0.12 | air | patent surface 6 |
| 20 | 3.2544 | 3.8164 | 1.88298 / 40.8 | element 13, patent surface 5 |
| 21 | 1.3252 | 0.53 | 1.5163 / 64.2 | element 14, patent surface 4 |
| 22 | infinity | 0.16 | 1.51483 / 41 | patent surface 3 |
| 23 | infinity | 0.17 | 1.52426 / 54.3 | patent surface 2 |
| 24 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | table or the text next to it |

## Printed but not compared

- Working distance 0.16 and magnification 60: not a property of the lens alone, because it depends
  on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.4 gives an RMS wavefront error of 0.003
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints a field number of 22 and a magnification of 60.
