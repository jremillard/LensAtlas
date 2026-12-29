# Microscope zoom objective, 24 elements

- lens: US6674582B2/example-14
- source: US6674582B2
- example: Example 14
- type: microscope zoom objective
- elements: 24
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- magnification: 0.02 to 0.1
- numerical_aperture: 0.25 to 0.7
- wavelength_um: 0.5876
- reading: program

## Description

A microscope zoom objective by Olympus Corporation from the patent "Microscope zoom objective lens".
It has 24 elements and 1 aspheric surface. The magnification from the specimen to the image goes
from 10 to 50. The table has everything from the cover glass to the image, with the tube lens. The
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

- Object at a distance of 157.0442 from surface 1, the printed distance to the image.
- Stop: surface 24. The patent only says that the stop is in this air space.
- Aperture: numerical aperture at the specimen, see the table.
- Field: object heights up to 11.
- Specimen: at the last surface, where the paraxial focus is.

| position | magnification | d15 | d21 | d26 | d32 | numerical aperture | stop diameter |
|---|---|---|---|---|---|---|---|
| 1 | 0.1 | 0.09132 | 13.379 | 0.1 | 31.79069 | 0.25 | 3.7736 |
| 2 | 0.05 | 6.20702 | 7.64936 | 11.87463 | 19.63 | 0.4 | 6.0648 |
| 3 | 0.02 | 17.25153 | 0.35 | 6.19564 | 21.56384 | 0.7 | 10.7856 |

The spaces d change between the positions. Their numbers are those of the patent.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.6619 | 3.0298 | 1.6445 / 40.82 | element 1, patent surface 38 |
| 2 | 50.71 | 6.0238 | 1.834 / 37.17 | element 2, patent surface 37 |
| 3 | -84.3099 | 0.6973 | air | patent surface 36 |
| 4 | 102.848 | 3.4742 | 1.8061 / 40.95 | element 3, patent surface 35 |
| 5 | 37.5679 | 7.7321 | 1.48749 / 70.21 | element 4, patent surface 34 |
| 6 | -68.7541 | d32 | air | patent surface 33 |
| 7 | -15.4453 | 2.4369 | 1.76182 / 26.52 | element 5, patent surface 32 |
| 8 | -11.0269 | 1.5616 | 1.48749 / 70.23 | element 6, patent surface 31 |
| 9 | 27.9057 | 1.5488 | air | patent surface 30 |
| 10 | -26.8697 | 1.5245 | 1.72151 / 29.23 | element 7, patent surface 29 |
| 11 | -48.9683 | 2.2306 | 1.48749 / 70.23 | element 8, patent surface 28 |
| 12 | -17.5744 | d26 | air | patent surface 27 |
| 13 | 21.9993 | 3.3464 | 1.56907 / 71.3 | element 9, patent surface 26 |
| 14 | -43.2308 | 0.1 | air | patent surface 25 |
| 15 | 20.9516 | 3.6636 | 1.497 / 81.54 | element 10, patent surface 24 |
| 16 | -23.9718 | 1.7 | 1.76182 / 26.52 | element 11, patent surface 23 |
| 17 | -636.6315 | d21 | air | patent surface 22 |
| 18 | -425.3494 | 2.1265 | 1.80518 / 25.42 | element 12, patent surface 21 |
| 19 | -9.5433 | 0.9987 | 1.755 / 52.32 | element 13, patent surface 20 |
| 20 | 21.4981 | 1.063 | air | patent surface 19 |
| 21 | -14.1417 | 0.8814 | 1.755 / 52.32 | element 14, patent surface 18 |
| 22 | 10.3482 | 1.0769 | 1.6516 / 58.55 | element 15, patent surface 17 |
| 23 | 46.7467 | d15 | air | patent surface 16 |
| 24 | 90.2351 | 5.7099 | 1.43875 / 94.99 | element 16, patent surface 15 |
| 25 | -8.9276 | 1.8 | 1.834 / 37.16 | element 17, patent surface 14 |
| 26 | -15.2985 | 0.12 | air | patent surface 13 |
| 27 | 11.6431 | 3.6487 | 1.43875 / 94.99 | element 18, asphere, patent surface 12 |
| 28 | 37.2729 | 0.1 | air | patent surface 11 |
| 29 | 13.5942 | 3.5349 | 1.43875 / 94.99 | element 19, patent surface 10 |
| 30 | 39.2791 | 1.6487 | 1.804 / 46.57 | element 20, patent surface 9 |
| 31 | 13.0279 | 4.03 | 1.43875 / 94.99 | element 21, patent surface 8 |
| 32 | -27.6788 | 0.1 | air | patent surface 7 |
| 33 | 9.8668 | 3.3714 | 1.497 / 81.54 | element 22, patent surface 6 |
| 34 | 96.3863 | 0.12 | air | patent surface 5 |
| 35 | 5.936 | 4.0296 | 1.48749 / 70.23 | element 23, patent surface 4 |
| 36 | -15.3023 | 0.95 | 1.834 / 37.16 | element 24, patent surface 3 |
| 37 | 4.6838 | 1.0467 | air | patent surface 2 |
| 38 | infinity | 0.17 | 1.521 / 56.02 | patent surface 1 |
| 39 | infinity | 0 | air | patent surface 0, to the specimen |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 27 | -0.0787 | -6.9409E-05 | -4.4095E-07 | 3.1306E-10 | -2.5936E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification, absolute value, object at the given distance | position 1 | 0.1 |  | 0.0005 | printed | printed magnification 10 from the specimen to the image, here the other way round |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.05 |  | 0.00025 | printed | printed magnification 20 from the specimen to the image, here the other way round |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.02 |  | 0.0001 | printed | printed magnification 50 from the specimen to the image, here the other way round |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed magnification follows from
  it, within 0.6 %.
- The patent prints IH = 11 for the image height, 22 fields and the diameter of the stop for every
  position. The numerical aperture is at the specimen, the side the light goes to here.
- The patent does not print where the stop stands. It has it between the first two lens groups of
  its own count, near the back focus of the first, and says that it need not move. This space
  shrinks to a fraction of a millimeter, so the stop is put on its fixed side, surface 24.
