# Microscope zoom objective, 20 elements

- lens: US6674582B2/example-10
- source: US6674582B2
- example: Example 10
- type: microscope zoom objective
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- magnification: 0.025 to 0.1
- numerical_aperture: 0.25 to 0.65
- wavelength_um: 0.5876
- reading: program

## Description

A microscope zoom objective by Olympus Corporation from the patent "Microscope zoom objective lens".
It has 20 elements and 1 aspheric surface. The magnification from the specimen to the image goes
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
| 1 | 0.1 | 2.90471 | 13.81621 | 30.47728 | 0.25 | 4.18 |
| 2 | 0.05 | 7.02218 | 9.39132 | 30.7847 | 0.4 | 6.73 |
| 3 | 0.025 | 9.08107 | 0.54182 | 37.57531 | 0.65 | 11.03 |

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
| 7 | 36.9985 | 3.765 | 1.497 / 81.54 | element 5, patent surface 28 |
| 8 | -37.3998 | 1.95 | 1.76182 / 26.52 | element 6, patent surface 27 |
| 9 | -109.3114 | 0.1 | air | patent surface 26 |
| 10 | 22.7327 | 2.965 | 1.497 / 81.54 | element 7, patent surface 25 |
| 11 | 578.072 | d23 | air | patent surface 24 |
| 12 | infinity | 1.9816 | 1.74 / 28.3 | element 8, patent surface 23 |
| 13 | -14.0731 | 0.99 | 1.72916 / 54.68 | element 9, patent surface 22 |
| 14 | 9.3583 | 1.0237 | air | patent surface 21 |
| 15 | -8.7512 | 0.937 | 1.67003 / 47.23 | element 10, patent surface 20 |
| 16 | 7.829 | 1.56 | 1.80518 / 25.42 | element 11, patent surface 19 |
| 17 | 39.6951 | d17 | air | patent surface 18 |
| 18 | infinity | 2.7635 | air | patent surface 17, stop |
| 19 | 56.7416 | 5.985 | 1.43875 / 94.99 | element 12, patent surface 16 |
| 20 | -8.0689 | 1.66 | 1.804 / 46.57 | element 13, patent surface 15 |
| 21 | -17.5164 | 0.1 | air | patent surface 14 |
| 22 | 22.8474 | 5.3 | 1.43875 / 94.99 | element 14, patent surface 13 |
| 23 | -26.2537 | 0.1 | air | patent surface 12 |
| 24 | 16.0632 | 4.94 | 1.497 / 81.54 | element 15, asphere, patent surface 11 |
| 25 | -31.338 | 0.1 | air | patent surface 10 |
| 26 | 13.8083 | 4.62 | 1.43875 / 94.99 | element 16, patent surface 9 |
| 27 | -19.9591 | 1.642 | 1.741 / 52.64 | element 17, patent surface 8 |
| 28 | 7.0306 | 5.093 | 1.497 / 81.54 | element 18, patent surface 7 |
| 29 | -12.8957 | 0.4471 | air | patent surface 6 |
| 30 | 4.9396 | 2.3777 | 1.48749 / 70.23 | element 19, patent surface 5 |
| 31 | -253.4277 | 1.02 | 1.7847 / 26.29 | element 20, patent surface 4 |
| 32 | 4.9361 | 1.2112 | air | patent surface 3 |
| 33 | infinity | 0.17 | 1.521 / 56.02 | patent surface 2 |
| 34 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 24 | -0.0639 | -6.3528E-05 | -2.5357E-07 | -1.0715E-09 | 0 |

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
