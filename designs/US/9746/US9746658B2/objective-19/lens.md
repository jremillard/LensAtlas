# Microscope objective, 25 elements, 9 mm, NA 1.35

- lens: US9746658B2/objective-19
- source: US9746658B2
- example: Objective 19
- type: microscope objective
- elements: 25
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- numerical_aperture: 1.35
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Objective for microscope". It has 25
elements with spherical surfaces only. The focal length is 9 mm, the numerical aperture on the side
of the specimen 1.35. The printed magnification is 20. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 24.3.
- Field: image heights up to 0.75.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.2452 | 4.197 | 1.88306 / 40.76 | element 1, patent surface 42 |
| 2 | -422.1492 | 0.1 | air | patent surface 41 |
| 3 | 24.7643 | 2.638 | 1.63779 / 42.41 | element 2, patent surface 40 |
| 4 | 29.1246 | 0.1 | air | patent surface 39 |
| 5 | 24.2264 | 4.143 | 1.73806 / 32.26 | element 3, patent surface 38 |
| 6 | 37.4278 | 1.009 | 1.88306 / 40.76 | element 4, patent surface 37 |
| 7 | 20.4267 | 4.395 | air | patent surface 36 |
| 8 | 78.6093 | 0.9 | 1.75504 / 52.32 | element 5, patent surface 35 |
| 9 | 26.3219 | 4.508 | air | patent surface 34 |
| 10 | -81.0144 | 0.8 | 1.61803 / 63.33 | element 6, patent surface 33 |
| 11 | 58.6989 | 42.292 | air | patent surface 32 |
| 12 | 55.0586 | 2.117 | 1.73806 / 32.26 | element 7, patent surface 31 |
| 13 | 151.4859 | 0.9 | 1.49702 / 81.54 | element 8, patent surface 30 |
| 14 | 34.4437 | 9.956 | air | patent surface 29 |
| 15 | -19.076 | 5.226 | 1.73806 / 32.26 | element 9, patent surface 28 |
| 16 | -87.4837 | 8.957 | 1.49702 / 81.54 | element 10, patent surface 27 |
| 17 | -41.3866 | 0.853 | air | patent surface 26 |
| 18 | -138.8114 | 20.983 | 1.43876 / 94.93 | element 11, patent surface 25 |
| 19 | -29.7904 | 4.191 | 1.63779 / 42.41 | element 12, patent surface 24 |
| 20 | -37.3445 | 0.1 | air | patent surface 23 |
| 21 | -334.4963 | 14.643 | 1.43876 / 94.93 | element 13, patent surface 22 |
| 22 | -40.669 | 2 | 1.75504 / 52.32 | element 14, patent surface 21 |
| 23 | -85.8487 | 0.1 | air | patent surface 20 |
| 24 | 150.7597 | 22.221 | 1.43876 / 94.93 | element 15, patent surface 19 |
| 25 | -49.4844 | 2.3 | 1.75504 / 52.32 | element 16, patent surface 18 |
| 26 | -184.2894 | 4.59 | 1.84676 / 23.78 | element 17, patent surface 17 |
| 27 | -103.753 | 0.1 | air | patent surface 16 |
| 28 | 78.5986 | 23.795 | 1.43876 / 94.93 | element 18, patent surface 15 |
| 29 | -88.0169 | 5.662 | 1.63779 / 42.41 | element 19, patent surface 14 |
| 30 | 74.6831 | 20.692 | 1.43876 / 94.93 | element 20, patent surface 13 |
| 31 | -111.3362 | 0.1 | air | patent surface 12 |
| 32 | 1334.3709 | 3.119 | 1.5691 / 71.3 | element 21, patent surface 11 |
| 33 | -461.9394 | 0.1 | air | patent surface 10 |
| 34 | 61.8679 | 10.855 | 1.5691 / 71.3 | element 22, patent surface 9 |
| 35 | 230.6251 | 0.1 | air | patent surface 8 |
| 36 | 29.8313 | 24.581 | 1.5691 / 71.3 | element 23, patent surface 7 |
| 37 | 40.4034 | 0.696 | air | patent surface 6 |
| 38 | 16.1427 | 13.764 | 1.88306 / 40.76 | element 24, patent surface 5 |
| 39 | 6.7369 | 1.549 | 1.51635 / 64.14 | element 25, patent surface 4 |
| 40 | infinity | 0.5 | 1.51486 / 41 | patent surface 3 |
| 41 | infinity | 0.17 | 1.52347 / 54.41 | patent surface 2 |
| 42 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.036 | printed | table or the text next to it |

## Printed but not compared

- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.35 gives an RMS wavefront error of 0.004
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints a field number of 30 and a magnification of 20.
