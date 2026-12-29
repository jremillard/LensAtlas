# Microscope zoom objective, 20 elements

- lens: US6674582B2/example-1
- source: US6674582B2
- example: Example 1
- type: microscope zoom objective
- elements: 20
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
It has 20 elements with spherical surfaces only. The magnification from the specimen to the image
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

| position | magnification | d18 | d24 | d29 | numerical aperture | stop diameter |
|---|---|---|---|---|---|---|
| 1 | 0.1 | 1.50356 | 12.6587 | 84.32435 | 0.25 | 4.2088 |
| 2 | 0.05 | 20.3202 | 8.6095 | 69.55691 | 0.4 | 6.7442 |
| 3 | 0.025 | 29.72845 | 0.5111 | 68.24706 | 0.6 | 10.1344 |

The spaces d change between the positions. Their numbers are those of the patent.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.6619 | 3.0298 | 1.6445 / 40.82 | element 1, patent surface 35 |
| 2 | 50.71 | 6.0238 | 1.834 / 37.17 | element 2, patent surface 34 |
| 3 | -84.3099 | 0.6973 | air | patent surface 33 |
| 4 | 102.8477 | 3.4742 | 1.8061 / 40.95 | element 3, patent surface 32 |
| 5 | 37.5679 | 7.7321 | 1.48749 / 70.21 | element 4, patent surface 31 |
| 6 | -68.7541 | d29 | air | patent surface 30 |
| 7 | 29.2453 | 3.7906 | 1.48749 / 70.23 | element 5, patent surface 29 |
| 8 | -27.3412 | 2.5 | 1.7185 / 33.52 | element 6, patent surface 28 |
| 9 | -200.2317 | 0.1 | air | patent surface 27 |
| 10 | 44.9254 | 2.4841 | 1.48749 / 70.23 | element 7, patent surface 26 |
| 11 | -90.7258 | d24 | air | patent surface 25 |
| 12 | 84.0355 | 2.1115 | 1.80518 / 25.42 | element 8, patent surface 24 |
| 13 | -14.2484 | 1.0203 | 1.51823 / 58.9 | element 9, patent surface 23 |
| 14 | 16.7672 | 1.4452 | air | patent surface 22 |
| 15 | -13.0278 | 1.5 | 1.7552 / 27.51 | element 10, patent surface 21 |
| 16 | -24.5965 | 2.2472 | 1.741 / 52.64 | element 11, patent surface 20 |
| 17 | 32.4034 | d18 | air | patent surface 19 |
| 18 | infinity | 3.3779 | air | patent surface 18, stop |
| 19 | 136.7298 | 2.0367 | 1.51823 / 58.9 | element 12, patent surface 17 |
| 20 | -50.6501 | 0.1 | air | patent surface 16 |
| 21 | 37.5765 | 3.9815 | 1.43875 / 94.99 | element 13, patent surface 15 |
| 22 | -9.1121 | 3.3424 | 1.804 / 46.57 | element 14, patent surface 14 |
| 23 | -51.9492 | 0.1 | air | patent surface 13 |
| 24 | 21.4783 | 2.5665 | 1.497 / 81.54 | element 15, patent surface 12 |
| 25 | -101.2916 | 0.15 | air | patent surface 11 |
| 26 | 14.6612 | 5.7435 | 1.497 / 81.54 | element 16, patent surface 10 |
| 27 | -13.3863 | 2.2857 | 1.788 / 47.37 | element 17, patent surface 9 |
| 28 | -46.2811 | 0.1 | air | patent surface 8 |
| 29 | 12.5242 | 2.9416 | 1.56907 / 71.3 | element 18, patent surface 7 |
| 30 | -42.787 | 0.1 | air | patent surface 6 |
| 31 | 8.7211 | 4.789 | 1.651 / 56.16 | element 19, patent surface 5 |
| 32 | -5.9444 | 1.2783 | 1.834 / 37.16 | element 20, patent surface 4 |
| 33 | 6.7337 | 1.2514 | air | patent surface 3 |
| 34 | infinity | 0.17 | 1.521 / 56.02 | patent surface 2 |
| 35 | infinity | 0 | air | patent surface 1, to the specimen |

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

- The table was read by a program. The lens was only taken if the printed magnification follows from
  it, within 0.6 %.
- The patent prints IH = 11 for the image height, 22 fields and the diameter of the stop for every
  position. The numerical aperture is at the specimen, the side the light goes to here.
