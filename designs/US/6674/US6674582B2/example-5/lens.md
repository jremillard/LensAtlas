# Microscope zoom objective, 22 elements

- lens: US6674582B2/example-5
- source: US6674582B2
- example: Example 5
- type: microscope zoom objective
- elements: 22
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
It has 22 elements with spherical surfaces only. The magnification from the specimen to the image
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

| position | magnification | d18 | d25 | d31 | numerical aperture | stop diameter |
|---|---|---|---|---|---|---|
| 1 | 0.1 | 3.0614 | 14.7575 | 56.8364 | 0.25 | 4.7882 |
| 2 | 0.05 | 6.83529 | 7.8804 | 59.93961 | 0.4 | 7.6802 |
| 3 | 0.0333333 | 8.0932 | 1.0034 | 65.5587 | 0.55 | 10.596 |

The spaces d change between the positions. Their numbers are those of the patent.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.6619 | 3.0298 | 1.6445 / 40.82 | element 1, patent surface 37 |
| 2 | 50.71 | 6.0238 | 1.834 / 37.17 | element 2, patent surface 36 |
| 3 | -84.3099 | 0.6973 | air | patent surface 35 |
| 4 | 102.8477 | 3.4742 | 1.8061 / 40.95 | element 3, patent surface 34 |
| 5 | 37.5679 | 7.7321 | 1.48749 / 70.21 | element 4, patent surface 33 |
| 6 | -68.7541 | d31 | air | patent surface 32 |
| 7 | 35.3886 | 5.9392 | 1.497 / 81.54 | element 5, patent surface 31 |
| 8 | -43.1902 | 2.5213 | 1.7185 / 33.52 | element 6, patent surface 30 |
| 9 | -83.1011 | 0.96 | air | patent surface 29 |
| 10 | 35.8407 | 6.968 | 1.51633 / 64.14 | element 7, patent surface 28 |
| 11 | -55.8408 | 2 | 1.59551 / 39.24 | element 8, patent surface 27 |
| 12 | 73.3038 | d25 | air | patent surface 26 |
| 13 | -25.9848 | 2.0037 | 1.834 / 37.16 | element 9, patent surface 25 |
| 14 | -11.3351 | 1.7953 | 1.5725 / 57.74 | element 10, patent surface 24 |
| 15 | 13.2878 | 1.2264 | air | patent surface 23 |
| 16 | -10.4294 | 3.1734 | 1.80518 / 25.42 | element 11, patent surface 22 |
| 17 | -8.6825 | 1.4188 | 1.6968 / 55.53 | element 12, patent surface 21 |
| 18 | 12.715 | 6.3045 | 1.80518 / 25.42 | element 13, patent surface 20 |
| 19 | 50.6542 | d18 | air | patent surface 19 |
| 20 | infinity | 0.7 | air | patent surface 18, stop |
| 21 | 331.8308 | 2.7489 | 1.56907 / 71.3 | element 14, patent surface 17 |
| 22 | -25.1987 | 1.9346 | air | patent surface 16 |
| 23 | 48.793 | 6.9642 | 1.43875 / 94.99 | element 15, patent surface 15 |
| 24 | -11.2851 | 1.5 | 1.834 / 37.16 | element 16, patent surface 14 |
| 25 | -29.8741 | 0.1 | air | patent surface 13 |
| 26 | 18.8068 | 6.5164 | 1.497 / 81.54 | element 17, patent surface 12 |
| 27 | -492.756 | 0.2931 | air | patent surface 11 |
| 28 | 15.8587 | 5.7034 | 1.43875 / 94.99 | element 18, patent surface 10 |
| 29 | -16.2558 | 1.5205 | 1.8061 / 40.92 | element 19, patent surface 9 |
| 30 | -150.294 | 0.5615 | air | patent surface 8 |
| 31 | 13.6112 | 3.6239 | 1.755 / 52.32 | element 20, patent surface 7 |
| 32 | -75.6687 | 0.2273 | air | patent surface 6 |
| 33 | 9.6255 | 4.2101 | 1.48749 / 70.23 | element 21, patent surface 5 |
| 34 | -10.3506 | 3.3657 | 1.8061 / 40.92 | element 22, patent surface 4 |
| 35 | 9.5638 | 0.8945 | air | patent surface 3 |
| 36 | infinity | 0.17 | 1.521 / 56.02 | patent surface 2 |
| 37 | infinity | 0 | air | patent surface 1, to the specimen |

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

- The patent prints the magnifications 20 and 30 over the wrong columns of spaces. The spaces
  printed under 20 give 30 and the image is in the printed plane, and the other way round. The table
  here has them the right way.
- The table was read by a program. The lens was only taken if the printed magnification follows from
  it, within 0.6 %.
- The patent prints IH = 11 for the image height, 22 fields and the diameter of the stop for every
  position. The numerical aperture is at the specimen, the side the light goes to here.
