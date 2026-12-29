# Microscope system, 21 elements, 6.57 mm, NA 0.9

- lens: US9939622B2/table-4
- source: US9939622B2
- example: Table 4
- type: microscope system
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.57
- numerical_aperture: 0.9
- wavelength_um: 0.5876
- reading: program

## Description

A microscope system by OLYMPUS CORPORATION from the patent "Microscope optical system". It has 21
elements with spherical surfaces only. The focal length is 6.57 mm, the numerical aperture on the
side of the specimen 0.9. The printed magnification is 10.6.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 11.826.
- Field: image heights up to 0.75.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -58.4345 | 3 | 1.49702 / 81.54 | element 1, patent surface 40 |
| 2 | 282.6302 | 5 | 1.88306 / 40.76 | element 2, patent surface 39 |
| 3 | -20.0714 | 0.1 | air | patent surface 38 |
| 4 | 498.9898 | 0.8 | 1.88306 / 40.76 | element 3, patent surface 37 |
| 5 | 17.1469 | 3.747 | air | patent surface 36 |
| 6 | -9.1156 | 6 | 1.84676 / 23.88 | element 4, patent surface 35 |
| 7 | 213.4739 | 4.253 | 1.49702 / 81.54 | element 5, patent surface 34 |
| 8 | -16.5829 | 1.264 | air | patent surface 33 |
| 9 | 99.5836 | 4.799 | 1.63779 / 42.41 | element 6, patent surface 32 |
| 10 | -24.2617 | 1.1 | 1.49702 / 81.54 | element 7, patent surface 31 |
| 11 | 34.3442 | 2.908 | air | patent surface 30 |
| 12 | 75.3103 | 4.392 | 1.84676 / 23.88 | element 8, patent surface 29 |
| 13 | -44.9208 | 0.1 | air | patent surface 28 |
| 14 | infinity | 30 | 1.52292 / 59.89 | patent surface 27 |
| 15 | infinity | 0.1 | air | patent surface 26 |
| 16 | 17.4216 | 6 | 1.73806 / 32.26 | element 9, patent surface 25 |
| 17 | 16.129 | 7.413 | air | patent surface 24 |
| 18 | -73.3543 | 1.1 | 1.74956 / 35.33 | element 10, patent surface 23 |
| 19 | 22.7869 | 1.317 | air | patent surface 22 |
| 20 | 32.5169 | 11.56 | 1.43876 / 94.93 | element 11, patent surface 21 |
| 21 | -200 | 0.1 | air | patent surface 20 |
| 22 | 84.7381 | 6.243 | 1.43876 / 94.93 | element 12, patent surface 19 |
| 23 | -32.2216 | 1.1 | 1.63779 / 42.41 | element 13, patent surface 18 |
| 24 | -60.0663 | 0.21 | air | patent surface 17 |
| 25 | 39.4928 | 14.221 | 1.43876 / 94.93 | element 14, patent surface 16 |
| 26 | -20.8827 | 1 | 1.63779 / 42.41 | element 15, patent surface 15 |
| 27 | -49.7276 | 0.22 | air | patent surface 14 |
| 28 | 24.1358 | 11.893 | 1.43876 / 94.93 | element 16, patent surface 13 |
| 29 | -73.8361 | 1 | 1.63779 / 42.41 | element 17, patent surface 12 |
| 30 | 18.9811 | 9.609 | 1.43876 / 94.93 | element 18, patent surface 11 |
| 31 | -206.4974 | 0.11 | air | patent surface 10 |
| 32 | 30.5189 | 3.703 | 1.49702 / 81.54 | element 19, patent surface 9 |
| 33 | 126.7745 | 0.11 | air | patent surface 8 |
| 34 | 26 | 3.419 | 1.88306 / 40.76 | element 20, patent surface 7 |
| 35 | 33.9927 | 0.1 | air | patent surface 6 |
| 36 | 11.7647 | 10.915 | 1.88306 / 40.76 | element 21, patent surface 5 |
| 37 | 13.0731 | 2.027 | air | patent surface 4 |
| 38 | infinity | 0.15 | 1.52103 / 56.02 | patent surface 3 |
| 39 | infinity | -0.61945 | air | patent surface 2, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.57 | mm | 0.0263 | printed | table or the text next to it |

## Printed but not compared

- Magnification 10.6: not compared, only the focal length is.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.9 gives an RMS wavefront error of 0.015
  waves on the axis, at the best focus, with the specimen at the printed working distance and the
  image at a finite distance. This is a check of the reading, not a printed value.
- Field: the patent prints an image height of 7.95 and a magnification of 10.6, and the light is
  traced backwards here.
