# Microscope zoom objective, 23 elements

- lens: US6674582B2/example-2
- source: US6674582B2
- example: Example 2
- type: microscope zoom objective
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- magnification: 0.0333333 to 0.1
- numerical_aperture: 0.25 to 0.55
- wavelength_um: 0.5876
- reading: program

## Description

A microscope zoom objective by Olympus Corporation from the patent "Microscope zoom objective lens".
It has 23 elements with spherical surfaces only. The magnification from the specimen to the image
goes from 10 to 30. The table has everything from the cover glass to the image, with the tube lens.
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
- Stop: surface 20.
- Aperture: numerical aperture at the specimen, see the table.
- Field: object heights up to 11.
- Specimen: at the last surface, where the paraxial focus is.

| position | magnification | d20 | d27 | d33 | numerical aperture | stop diameter |
|---|---|---|---|---|---|---|
| 1 | 0.1 | 3.69938 | 8.4951 | 75.63512 | 0.25 | 5.1554 |
| 2 | 0.05 | 8.15942 | 4.8404 | 74.82978 | 0.4 | 8.2924 |
| 3 | 0.0333333 | 9.64603 | 1.1858 | 76.99777 | 0.55 | 11.48 |

The spaces d change between the positions. Their numbers are those of the patent.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.6619 | 3.0298 | 1.6445 / 40.82 | element 1, patent surface 39 |
| 2 | 50.71 | 6.0238 | 1.834 / 37.17 | element 2, patent surface 38 |
| 3 | -84.3099 | 0.6973 | air | patent surface 37 |
| 4 | 102.8477 | 3.4742 | 1.8061 / 40.95 | element 3, patent surface 36 |
| 5 | 37.5679 | 7.7321 | 1.48749 / 70.21 | element 4, patent surface 35 |
| 6 | -68.7541 | d33 | air | patent surface 34 |
| 7 | 30.4422 | 4.63 | 1.497 / 81.54 | element 5, patent surface 33 |
| 8 | -31.9759 | 2.4973 | 1.7185 / 33.52 | element 6, patent surface 32 |
| 9 | -93.0066 | 0.1 | air | patent surface 31 |
| 10 | 21.6991 | 4.1948 | 1.497 / 81.54 | element 7, patent surface 30 |
| 11 | -41.8065 | 2 | 1.762 / 40.1 | element 8, patent surface 29 |
| 12 | -109.4189 | d27 | air | patent surface 28 |
| 13 | -41.1135 | 2 | 1.80518 / 25.42 | element 9, patent surface 27 |
| 14 | -9.9751 | 1 | 1.51823 / 58.9 | element 10, patent surface 26 |
| 15 | 7.5666 | 1.5433 | air | patent surface 25 |
| 16 | -7.4509 | 3.6611 | 1.78472 / 25.68 | element 11, patent surface 24 |
| 17 | -8.7892 | 1.3688 | 1.741 / 52.64 | element 12, patent surface 23 |
| 18 | 17.643 | 2.4556 | 1.76182 / 26.52 | element 13, patent surface 22 |
| 19 | 174.9921 | d20 | air | patent surface 21 |
| 20 | infinity | 0.7027 | air | patent surface 20, stop |
| 21 | -156.282 | 2.4089 | 1.755 / 52.32 | element 14, patent surface 19 |
| 22 | -21.9 | 3.1111 | air | patent surface 18 |
| 23 | 39.0207 | 4.4291 | 1.43875 / 94.99 | element 15, patent surface 17 |
| 24 | -10.6152 | 1.5 | 1.834 / 37.16 | element 16, patent surface 16 |
| 25 | -78.429 | 0.1 | air | patent surface 15 |
| 26 | 22.6293 | 2.6142 | 1.755 / 52.32 | element 17, patent surface 14 |
| 27 | -403.3639 | 0.1886 | air | patent surface 13 |
| 28 | 45.9781 | 2.6003 | 1.497 / 81.54 | element 18, patent surface 12 |
| 29 | -37.5871 | 0.2288 | air | patent surface 11 |
| 30 | 17.3463 | 5.6036 | 1.43875 / 94.99 | element 19, patent surface 10 |
| 31 | -15.1444 | 1.5119 | 1.755 / 52.32 | element 20, patent surface 9 |
| 32 | 117.4806 | 0.3039 | air | patent surface 8 |
| 33 | 11.9302 | 2.9333 | 1.497 / 81.54 | element 21, patent surface 7 |
| 34 | -40.7184 | 0.1438 | air | patent surface 6 |
| 35 | 10.6379 | 4.1924 | 1.48749 / 70.23 | element 22, patent surface 5 |
| 36 | -8.8314 | 2.7211 | 1.834 / 37.16 | element 23, patent surface 4 |
| 37 | 29.0283 | 1.2558 | air | patent surface 3 |
| 38 | infinity | 0.17 | 1.521 / 56.02 | patent surface 2 |
| 39 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification, absolute value, object at the given distance | position 1 | 0.1 |  | 0.0005 | printed | printed magnification 10 from the specimen to the image, here the other way round |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.05 |  | 0.00025 | printed | printed magnification 20 from the specimen to the image, here the other way round |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.0333333 |  | 0.000167 | printed | printed magnification 30 from the specimen to the image, here the other way round |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 0.69938 for the first moving space at 10x. That is a misprint: only with 3.69938
  do the spaces have the same sum at all positions, and only then the magnification is 10 and the
  image is in the printed plane. The table has 3.69938.
- The table was read by a program. The lens was only taken if the printed magnification follows from
  it, within 0.6 %.
- The patent prints IH = 11 for the image height, 22 fields and the diameter of the stop for every
  position. The numerical aperture is at the specimen, the side the light goes to here.
