# Microscope zoom objective, 21 elements

- lens: US6674582B2/example-4
- source: US6674582B2
- example: Example 4
- type: microscope zoom objective
- elements: 21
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
It has 21 elements with spherical surfaces only. The magnification from the specimen to the image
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
- Stop: surface 18.
- Aperture: numerical aperture at the specimen, see the table.
- Field: object heights up to 11.
- Specimen: at the last surface, where the paraxial focus is.

| position | magnification | d20 | d26 | d31 | numerical aperture | stop diameter |
|---|---|---|---|---|---|---|
| 1 | 0.1 | 0.596 | 48.8858 | 51.9947 | 0.25 | 3.7168 |
| 2 | 0.05 | 22.1568 | 24.7095 | 54.6102 | 0.4 | 5.9484 |
| 3 | 0.0333333 | 29.3437 | 0.5332 | 71.5996 | 0.55 | 8.179 |

The spaces d change between the positions. Their numbers are those of the patent.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.6619 | 3.0298 | 1.6445 / 40.82 | element 1, patent surface 37 |
| 2 | 50.71 | 6.0238 | 1.834 / 37.17 | element 2, patent surface 36 |
| 3 | -84.3099 | 0.6973 | air | patent surface 35 |
| 4 | 102.8477 | 3.4742 | 1.8061 / 40.95 | element 3, patent surface 34 |
| 5 | 37.5679 | 7.7321 | 1.48749 / 70.23 | element 4, patent surface 33 |
| 6 | -68.7541 | d31 | air | patent surface 32 |
| 7 | 107.3929 | 3.2803 | 1.497 / 81.54 | element 5, patent surface 31 |
| 8 | -51.5972 | 2.6671 | 1.8061 / 40.92 | element 6, patent surface 30 |
| 9 | -306.9444 | 0.1 | air | patent surface 29 |
| 10 | 2533.9503 | 2 | 1.48749 / 70.23 | element 7, patent surface 28 |
| 11 | -74.2462 | d26 | air | patent surface 27 |
| 12 | 11.1597 | 3.973 | 1.80518 / 25.42 | element 8, patent surface 26 |
| 13 | 33.8899 | 1.3844 | 1.52249 / 59.84 | element 9, patent surface 25 |
| 14 | 7.1914 | 1.882 | air | patent surface 24 |
| 15 | -30.3865 | 1.6234 | 1.755 / 52.32 | element 10, patent surface 23 |
| 16 | -10.7939 | 1 | 1.80518 / 25.42 | element 11, patent surface 22 |
| 17 | 37.9426 | d20 | air | patent surface 21 |
| 18 | infinity | 1.6504 | air | patent surface 20, stop |
| 19 | -8.0383 | 2.2473 | 1.51742 / 52.43 | element 12, patent surface 19 |
| 20 | -20.4652 | 0.1 | air | patent surface 18 |
| 21 | 34.9543 | 3.7492 | 1.43875 / 94.99 | element 13, patent surface 17 |
| 22 | -10.0499 | 1.5 | 1.8061 / 40.92 | element 14, patent surface 16 |
| 23 | -13.5075 | 0.1 | air | patent surface 15 |
| 24 | 58.2051 | 1.6718 | 1.497 / 81.54 | element 15, patent surface 14 |
| 25 | -66.4302 | 0.1 | air | patent surface 13 |
| 26 | 28.9782 | 1.6676 | 1.497 / 81.54 | element 16, patent surface 12 |
| 27 | 420.0332 | 0.1 | air | patent surface 11 |
| 28 | 13.1386 | 4.6417 | 1.43875 / 94.99 | element 17, patent surface 10 |
| 29 | -13.8246 | 1.5 | 1.755 / 52.32 | element 18, patent surface 9 |
| 30 | 25.0084 | 0.454 | air | patent surface 8 |
| 31 | 10.848 | 3.0596 | 1.56907 / 71.3 | element 19, patent surface 7 |
| 32 | -31.3516 | 0.1 | air | patent surface 6 |
| 33 | 6.4314 | 3.8833 | 1.48749 / 72.23 | element 20, patent surface 5 |
| 34 | -35.9059 | 3.0098 | 1.7859 / 44.2 | element 21, patent surface 4 |
| 35 | 8.3465 | 0.9086 | air | patent surface 3 |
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

- The patent prints the Abbe number 72.23 for the glass of index 1.48749 at patent surface 5.
  Elsewhere it is 70.23, so this can be a misprint.
- The table was read by a program. The lens was only taken if the printed magnification follows from
  it, within 0.6 %.
- The patent prints IH = 11 for the image height, 22 fields and the diameter of the stop for every
  position. The numerical aperture is at the specimen, the side the light goes to here.
