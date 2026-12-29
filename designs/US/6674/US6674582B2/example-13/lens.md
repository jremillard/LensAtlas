# Microscope zoom objective, 22 elements

- lens: US6674582B2/example-13
- source: US6674582B2
- example: Example 13
- type: microscope zoom objective
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- magnification: 0.0125 to 0.05
- numerical_aperture: 0.4 to 0.77
- wavelength_um: 0.5876
- reading: program

## Description

A microscope zoom objective by Olympus Corporation from the patent "Microscope zoom objective lens".
It has 22 elements and 3 aspheric surfaces. The magnification from the specimen to the image goes
from 20 to 80. The table has everything from the cover glass to the image, with the tube lens. The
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

- Object at a distance of 157.037 from surface 1, the printed distance to the image.
- Stop: surface 23. The patent only says that the stop is in this air space.
- Aperture: numerical aperture at the specimen, see the table.
- Field: object heights up to 11.
- Specimen: at the last surface, where the paraxial focus is.

| position | magnification | d13 | d18 | d23 | d29 | numerical aperture | stop diameter |
|---|---|---|---|---|---|---|---|
| 1 | 0.05 | 0.3 | 13.14247 | 5.38548 | 19.20194 | 0.4 | 5.8654 |
| 2 | 0.025 | 8.99223 | 9.1427 | 1.06496 | 18.83 | 0.65 | 9.5918 |
| 3 | 0.0125 | 12.8866 | 0.5094 | 0.1 | 24.53389 | 0.77 | 11.4132 |

The spaces d change between the positions. Their numbers are those of the patent.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.6619 | 3.0298 | 1.6445 / 40.82 | element 1, patent surface 35 |
| 2 | 50.71 | 6.0238 | 1.834 / 37.17 | element 2, patent surface 34 |
| 3 | -84.3099 | 0.6973 | air | patent surface 33 |
| 4 | 102.848 | 3.4742 | 1.8061 / 40.95 | element 3, patent surface 32 |
| 5 | 37.5679 | 7.7321 | 1.48749 / 70.21 | element 4, patent surface 31 |
| 6 | -68.7541 | d29 | air | patent surface 30 |
| 7 | -71.2871 | 2.5581 | 1.80518 / 25.42 | element 5, patent surface 29 |
| 8 | -8.9353 | 1.5 | 1.51633 / 64.14 | element 6, patent surface 28 |
| 9 | 14.6275 | 3.7145 | air | patent surface 27 |
| 10 | -5.4561 | 2.7756 | 1.7552 / 27.51 | element 7, patent surface 26 |
| 11 | -257.9154 | 6.6402 | 1.804 / 46.57 | element 8, patent surface 25 |
| 12 | -11.0963 | d23 | air | asphere, patent surface 24 |
| 13 | 28.1402 | 2 | 1.7847 / 26.29 | element 9, patent surface 23 |
| 14 | 15.948 | 4.8003 | 1.43875 / 94.99 | element 10, patent surface 22 |
| 15 | -37.1991 | 0.1 | air | patent surface 21 |
| 16 | 18.9119 | 2.8978 | 1.56907 / 71.3 | element 11, patent surface 20 |
| 17 | 141.788 | d18 | air | patent surface 19 |
| 18 | 204.8764 | 2.0633 | 1.80518 / 25.42 | element 12, patent surface 18 |
| 19 | -10.3434 | 1 | 1.755 / 52.32 | element 13, patent surface 17 |
| 20 | 12.1308 | 1.3752 | air | patent surface 16 |
| 21 | -11.1272 | 1 | 1.7725 / 49.6 | element 14, patent surface 15 |
| 22 | -300.7783 | d13 | air | patent surface 14 |
| 23 | 12.2202 | 7.0227 | 1.43875 / 94.99 | element 15, patent surface 13 |
| 24 | -9.1408 | 1.8 | 1.834 / 37.16 | element 16, patent surface 12 |
| 25 | -26.2489 | 0.1 | air | patent surface 11 |
| 26 | 10.9826 | 4.6226 | 1.497 / 81.54 | element 17, asphere, patent surface 10 |
| 27 | -28.3148 | 1.8 | 1.755 / 52.32 | element 18, patent surface 9 |
| 28 | 55.3616 | 3.8931 | 1.497 / 81.54 | element 19, patent surface 8 |
| 29 | -17.302 | 0.1 | air | asphere, patent surface 7 |
| 30 | 8.6944 | 3.9419 | 1.56907 / 71.3 | element 20, patent surface 6 |
| 31 | 72.121 | 0.1 | air | patent surface 5 |
| 32 | 6.6576 | 3.7347 | 1.618 / 63.33 | element 21, patent surface 4 |
| 33 | -11.1876 | 1.4437 | 1.834 / 37.16 | element 22, patent surface 3 |
| 34 | 5.3778 | 0.8165 | air | patent surface 2 |
| 35 | infinity | 0.17 | 1.521 / 56.02 | patent surface 1 |
| 36 | infinity | 0 | air | patent surface 0, to the specimen |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.0047 | 9.7014E-07 | 2.9352E-09 | 1.0273E-13 | 6.5452E-13 |
| 26 | 0.1287 | -0.0002067 | -1.2544E-06 | -9.4915E-09 | -1.8356E-11 |
| 29 | -0.0009 | 3.852E-05 | -2.2226E-06 | 1.9103E-08 | -8.8322E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification, absolute value, object at the given distance | position 1 | 0.05 |  | 0.00025 | printed | printed magnification 20 from the specimen to the image, here the other way round |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.025 |  | 0.000125 | printed | printed magnification 40 from the specimen to the image, here the other way round |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.0125 |  | 6.25e-05 | printed | printed magnification 80 from the specimen to the image, here the other way round |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed magnification follows from
  it, within 0.6 %.
- The patent prints IH = 11 for the image height, 22 fields and the diameter of the stop for every
  position. The numerical aperture is at the specimen, the side the light goes to here.
- The patent does not print where the stop stands. It has it between the first two lens groups of
  its own count, near the back focus of the first, and says that it need not move. This space
  shrinks to a fraction of a millimeter, so the stop is put on its fixed side, surface 23.
