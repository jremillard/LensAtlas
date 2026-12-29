# Microscope zoom objective, 21 elements

- lens: US6674582B2/example-6
- source: US6674582B2
- example: Example 6
- type: microscope zoom objective
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- magnification: 0.025 to 0.1
- numerical_aperture: 0.25 to 0.6
- wavelength_um: 0.5876
- reading: program

## Description

A microscope zoom objective by Olympus Corporation from the patent "Microscope zoom objective lens".
It has 21 elements with spherical surfaces only. The magnification from the specimen to the image
goes from 10 to 40. The table has everything from the cover glass to the image, with the tube lens.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at a distance of 157.0375 from surface 1, the printed distance to the image.
- Stop: surface 18.
- Aperture: numerical aperture at the specimen, see the table.
- Field: object heights up to 11.
- Specimen: at the last surface, where the paraxial focus is.

| position | magnification | d19 | d25 | d30 | numerical aperture | stop diameter |
|---|---|---|---|---|---|---|
| 1 | 0.1 | 0.99814 | 15.19042 | 82.13944 | 0.25 | 4.429 |
| 2 | 0.05 | 28.9972 | 10.29361 | 59.03719 | 0.4 | 7.0904 |
| 3 | 0.025 | 42.9967 | 0.5 | 54.8313 | 0.6 | 10.6488 |

The spaces d change between the positions. Their numbers are those of the patent.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.6619 | 3.0298 | 1.6445 / 40.82 | element 1, patent surface 36 |
| 2 | 50.71 | 6.0238 | 1.834 / 37.17 | element 2, patent surface 35 |
| 3 | -84.3099 | 0.6973 | air | patent surface 34 |
| 4 | 102.8477 | 3.4742 | 1.8061 / 40.95 | element 3, patent surface 33 |
| 5 | 37.5679 | 7.7321 | 1.48749 / 70.21 | element 4, patent surface 32 |
| 6 | -68.7541 | d30 | air | patent surface 31 |
| 7 | -54.4101 | 2 | 1.7185 / 33.52 | element 5, patent surface 30 |
| 8 | 27.5562 | 4.7111 | 1.48749 / 70.23 | element 6, patent surface 29 |
| 9 | -33.9989 | 0.1 | air | patent surface 28 |
| 10 | 29.0219 | 3.2007 | 1.755 / 52.32 | element 7, patent surface 27 |
| 11 | -1064.6111 | d25 | air | patent surface 26 |
| 12 | 20.2064 | 3.3224 | 1.80518 / 25.42 | element 8, patent surface 25 |
| 13 | -18.5149 | 1.0014 | 1.51633 / 64.14 | element 9, patent surface 24 |
| 14 | 10.8896 | 2.2337 | air | patent surface 23 |
| 15 | -11.4964 | 3.2235 | 1.741 / 52.64 | element 10, patent surface 22 |
| 16 | -6.5094 | 1 | 1.68893 / 31.07 | element 11, patent surface 21 |
| 17 | 27.3478 | d19 | air | patent surface 20 |
| 18 | infinity | 1.5 | air | patent surface 19, stop |
| 19 | 93.4836 | 2.0653 | 1.48749 / 70.23 | element 12, patent surface 18 |
| 20 | -50.4649 | 0.5113 | air | patent surface 17 |
| 21 | 27.9432 | 3.9865 | 1.497 / 81.54 | element 13, patent surface 16 |
| 22 | -9.2471 | 1.5 | 1.755 / 52.32 | element 14, patent surface 15 |
| 23 | -128.1662 | 0.1914 | air | patent surface 14 |
| 24 | 17.2294 | 3.0422 | 1.497 / 81.54 | element 15, patent surface 13 |
| 25 | -26.49 | 1.5 | 1.6445 / 40.82 | element 16, patent surface 12 |
| 26 | 148.9692 | 0.4885 | air | patent surface 11 |
| 27 | 12.4231 | 4.6385 | 1.497 / 81.54 | element 17, patent surface 10 |
| 28 | -11.7194 | 3.6946 | 1.8061 / 40.92 | element 18, patent surface 9 |
| 29 | -19.1898 | 0.1 | air | patent surface 8 |
| 30 | 8.2813 | 2.3508 | 1.755 / 52.32 | element 19, patent surface 7 |
| 31 | 36.1528 | 0.1 | air | patent surface 6 |
| 32 | 9.2642 | 2.8008 | 1.48749 / 70.23 | element 20, patent surface 5 |
| 33 | -9.3364 | 1 | 1.8061 / 40.92 | element 21, patent surface 4 |
| 34 | 7.2882 | 1.2393 | air | patent surface 3 |
| 35 | infinity | 0.17 | 1.521 / 56.02 | patent surface 2 |
| 36 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification, absolute value, object at the given distance | position 1 | 0.1 |  | 0.0005 | printed | printed magnification 10 from the specimen to the image, here the other way round |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.05 |  | 0.00025 | printed | printed magnification 20 from the specimen to the image, here the other way round |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.025 |  | 0.000125 | printed | printed magnification 40 from the specimen to the image, here the other way round |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnifications 20 and 40 over the wrong columns of spaces. The spaces
  printed under 20 give 40 and the image is in the printed plane, and the other way round. The table
  here has them the right way.
- The table was read by a program. The lens was only taken if the printed magnification follows from
  it, within 0.6 %.
- The patent prints IH = 11 for the image height, 22 fields and the diameter of the stop for every
  position. The numerical aperture is at the specimen, the side the light goes to here.
