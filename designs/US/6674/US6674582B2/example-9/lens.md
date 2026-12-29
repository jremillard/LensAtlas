# Microscope zoom objective, 20 elements

- lens: US6674582B2/example-9
- source: US6674582B2
- example: Example 9
- type: microscope zoom objective
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- magnification: 0.025 to 0.1
- numerical_aperture: 0.25 to 0.7
- wavelength_um: 0.5876
- reading: program

## Description

A microscope zoom objective by Olympus Corporation from the patent "Microscope zoom objective lens".
It has 20 elements and 3 aspheric surfaces. The magnification from the specimen to the image goes
from 10 to 40. The table has everything from the cover glass to the image, with the tube lens. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 157.0436 from surface 1, the printed distance to the image.
- Stop: surface 18.
- Aperture: numerical aperture at the specimen, see the table.
- Field: object heights up to 11.
- Specimen: at the last surface, where the paraxial focus is.

| position | magnification | d17 | d23 | d28 | numerical aperture | stop diameter |
|---|---|---|---|---|---|---|
| 1 | 0.1 | 0.99158 | 29.48771 | 7.26951 | 0.25 | 4.125 |
| 2 | 0.05 | 3.64313 | 19.82495 | 14.28073 | 0.4 | 6.823 |
| 3 | 0.025 | 4.96891 | 0.49977 | 32.28012 | 0.7 | 19.295 |

The spaces d change between the positions. Their numbers are those of the patent.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.6619 | 3.0298 | 1.6445 / 40.82 | element 1, patent surface 34 |
| 2 | 50.71 | 6.0238 | 1.834 / 37.17 | element 2, patent surface 33 |
| 3 | -84.3099 | 0.6973 | air | patent surface 32 |
| 4 | 102.848 | 3.4742 | 1.8061 / 40.95 | element 3, patent surface 31 |
| 5 | 37.5679 | 7.7321 | 1.48749 / 70.21 | element 4, patent surface 30 |
| 6 | -68.7541 | d28 | air | patent surface 29 |
| 7 | 79.3145 | 4.585 | 1.497 / 81.54 | element 5, patent surface 28 |
| 8 | -54.4167 | 2 | 1.76182 / 26.52 | element 6, patent surface 27 |
| 9 | -132.2199 | 0.1 | air | patent surface 26 |
| 10 | 42.3948 | 3.644 | 1.56907 / 71.3 | element 7, patent surface 25 |
| 11 | 531.983 | d23 | air | patent surface 24 |
| 12 | -90.7682 | 1.9 | 1.74 / 28.3 | element 8, patent surface 23 |
| 13 | -10.8034 | 1 | 1.755 / 52.32 | element 9, patent surface 22 |
| 14 | 11.1509 | 1.2366 | air | patent surface 21 |
| 15 | -10.0314 | 1 | 1.67003 / 47.23 | element 10, patent surface 20 |
| 16 | 9.8807 | 5 | 1.80518 / 25.42 | element 11, patent surface 19 |
| 17 | 343.869 | d17 | air | patent surface 18 |
| 18 | infinity | 1.5 | air | patent surface 17, stop |
| 19 | 27.3134 | 7.834 | 1.43875 / 94.99 | element 12, patent surface 16 |
| 20 | -8.6521 | 1.8 | 1.804 / 46.57 | element 13, patent surface 15 |
| 21 | -16.7009 | 0.1 | air | patent surface 14 |
| 22 | 13.1119 | 6.716 | 1.43875 / 94.99 | element 14, asphere, patent surface 13 |
| 23 | -37.0658 | 1.5 | 1.834 / 37.16 | element 15, patent surface 12 |
| 24 | 95.4689 | 3.828 | 1.43875 / 94.99 | element 16, patent surface 11 |
| 25 | -35.9588 | 0.1 | air | asphere, patent surface 10 |
| 26 | 22.1172 | 3.414 | 1.43875 / 94.99 | element 17, patent surface 9 |
| 27 | -583.6711 | 0.1 | air | patent surface 8 |
| 28 | 15.3749 | 3.833 | 1.56907 / 71.3 | element 18, asphere, patent surface 7 |
| 29 | infinity | 0.1 | air | patent surface 6 |
| 30 | 9.9879 | 6.616 | 1.58913 / 61.14 | element 19, patent surface 5 |
| 31 | -9.0446 | 3.077 | 1.834 / 37.16 | element 20, patent surface 4 |
| 32 | 9.4339 | 1.0976 | air | patent surface 3 |
| 33 | infinity | 0.17 | 1.521 / 56.02 | patent surface 2 |
| 34 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | -0.8448 | -3.0742E-05 | -1.4891E-09 | 0 | 0 |
| 25 | 0 | -7.5356E-07 | -1.9643E-08 | 0 | 0 |
| 28 | 0 | -6.7137E-06 | 1.2296E-07 | 0 | 0 |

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
- The stop diameter of 19.295 at position 3 is printed that way. It does not fit the other two.
