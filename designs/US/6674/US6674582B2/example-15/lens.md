# Microscope zoom objective, 24 elements

- lens: US6674582B2/example-15
- source: US6674582B2
- example: Example 15
- type: microscope zoom objective
- elements: 24
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- magnification: 0.025 to 0.1
- numerical_aperture: 0.25 to 0.8
- wavelength_um: 0.5876
- reading: program

## Description

A microscope zoom objective by Olympus Corporation from the patent "Microscope zoom objective lens".
It has 24 elements and 1 aspheric surface. The magnification from the specimen to the image goes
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

- Object at a distance of 157.0429 from surface 1, the printed distance to the image.
- Stop: surface 24. The patent only says that the stop is in this air space.
- Aperture: numerical aperture at the specimen, see the table.
- Field: object heights up to 11.
- Image plane: the last thickness is calculated, the paraxial image at position 1.

| position | magnification | d15 | d21 | d26 | d32 | numerical aperture | stop diameter |
|---|---|---|---|---|---|---|---|
| 1 | 0.1 | 0.11998 | 14.4233 | 0.30176 | 27.13454 | 0.25 | 4.39788 |
| 2 | 0.05 | 6.42908 | 5.29924 | 10.23431 | 20.01694 | 0.4 | 7.08146 |
| 3 | 0.025 | 22.58975 | 0.29994 | 0.29994 | 18.79004 | 0.8 | 14.62196 |

The spaces d change between the positions. Their numbers are those of the patent.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.6619 | 3.0298 | 1.6445 / 40.82 | element 1, patent surface 38 |
| 2 | 50.71 | 6.0238 | 1.834 / 37.17 | element 2, patent surface 37 |
| 3 | -84.3099 | 0.6973 | air | patent surface 36 |
| 4 | 102.848 | 3.4742 | 1.8061 / 40.95 | element 3, patent surface 35 |
| 5 | 37.5379 | 7.7321 | 1.48749 / 70.21 | element 4, patent surface 34 |
| 6 | -68.7541 | d32 | air | patent surface 33 |
| 7 | -14.7362 | 2 | 1.76182 / 26.52 | element 5, patent surface 32 |
| 8 | -10.0325 | 1.555 | 1.48749 / 70.23 | element 6, patent surface 31 |
| 9 | 19.7504 | 2.1785 | air | patent surface 30 |
| 10 | -15.6445 | 1.16 | 1.7495 / 35.28 | element 7, patent surface 29 |
| 11 | -18.4908 | 1.734 | 1.6516 / 58.55 | element 8, patent surface 28 |
| 12 | -14.341 | d26 | air | patent surface 27 |
| 13 | 19.4396 | 3.554 | 1.56907 / 71.3 | element 9, patent surface 26 |
| 14 | -41.5479 | 0.1 | air | patent surface 25 |
| 15 | 18.9264 | 3.853 | 1.497 / 81.54 | element 10, patent surface 24 |
| 16 | -23.2485 | 1.662 | 1.76182 / 26.52 | element 11, patent surface 23 |
| 17 | 93.7329 | d21 | air | patent surface 22 |
| 18 | 73.7195 | 2.616 | 1.80518 / 25.42 | element 12, patent surface 21 |
| 19 | -11.0737 | 1 | 1.755 / 52.32 | element 13, patent surface 20 |
| 20 | 37.0731 | 1.0552 | air | patent surface 19 |
| 21 | -18.4364 | 0.9 | 1.741 / 52.64 | element 14, patent surface 18 |
| 22 | 74.928 | 1.123 | 1.7847 / 26.29 | element 15, patent surface 17 |
| 23 | 19.7607 | d15 | air | patent surface 16 |
| 24 | 17.613 | 6 | 1.43875 / 94.99 | element 16, patent surface 15 |
| 25 | -32.5105 | 1.8 | 1.834 / 37.16 | element 17, patent surface 14 |
| 26 | 215.137 | 0.12 | air | patent surface 13 |
| 27 | 32.3425 | 3.702 | 1.43875 / 94.99 | element 18, patent surface 12 |
| 28 | -35.5168 | 0.1 | air | asphere, patent surface 11 |
| 29 | 14.7095 | 5.133 | 1.43875 / 94.99 | element 19, patent surface 10 |
| 30 | -120.262 | 1.7 | 1.79952 / 42.22 | element 20, patent surface 9 |
| 31 | 21.0051 | 2.902 | 1.43875 / 94.99 | element 21, patent surface 8 |
| 32 | -873.3181 | 0.08 | air | patent surface 7 |
| 33 | 8.8997 | 4.169 | 1.56907 / 71.3 | element 22, patent surface 6 |
| 34 | 21.7561 | 0.12 | air | patent surface 5 |
| 35 | 6.0829 | 5.659 | 1.58913 / 61.14 | element 23, patent surface 4 |
| 36 | -24.4918 | 1 | 1.8061 / 40.92 | element 24, patent surface 3 |
| 37 | 5.2346 | 0.8747 | air | patent surface 2 |
| 38 | infinity | 0.17 | 1.521 / 56.02 | patent surface 1 |
| 39 | infinity | 0.00202 | air | patent surface 0, to the paraxial image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 28 | -0.3472 | 5.7751E-05 | 6.8382E-08 | -7.4419E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification, absolute value, object at the given distance | position 1 | 0.1 |  | 0.0005 | printed | printed magnification 10 from the specimen to the image, here the other way round |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.05 |  | 0.00025 | printed | printed magnification 20 from the specimen to the image, here the other way round |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.025 |  | 0.000125 | printed | printed magnification 40 from the specimen to the image, here the other way round |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the radius -37.5379 at patent surface 34. The other examples have the same tube
  lens with -37.5679, so this can be a misprint.
- The table was read by a program. The lens was only taken if the printed magnification follows from
  it, within 0.6 %.
- The patent prints IH = 11 for the image height, 22 fields and the diameter of the stop for every
  position. The numerical aperture is at the specimen, the side the light goes to here.
- The patent does not print where the stop stands. It has it between the first two lens groups of
  its own count, near the back focus of the first, and says that it need not move. This space
  shrinks to a fraction of a millimeter, so the stop is put on its fixed side, surface 24.
