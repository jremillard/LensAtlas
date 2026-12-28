# Microscope relay lens, 13 elements

- lens: US9958660B2/table-9
- source: US9958660B2
- example: Table 9
- type: microscope relay lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- magnification: 0.8 to 2
- wavelength_um: 0.5876
- reading: program

## Description

A microscope relay lens by OLYMPUS CORPORATION from the patent "Imaging apparatus including variable
power relay optical system". It has 13 elements with spherical surfaces only. The magnification from
the object to the image goes from 0.5 to 1.25. It takes the image of another lens and forms it
again, larger or smaller. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light goes from the image to the object here. The patent lists the surfaces from the object, so
  the order is turned round here and all radii have the other sign. The remarks have the surface
  numbers of the patent.

## System

- Object at a distance of 70.114 from surface 1, the printed distance to the image.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not read here. No expected value depends on it. Use an entrance pupil of 1 mm for
  drawings.
- Field: not read here.
- Image plane: the last thickness is calculated, the paraxial image at position 1.

| position | magnification | d10 | d15 | d18 |
|---|---|---|---|---|
| 1 | 2 | 16.659 | 46.728 | 1.228 |
| 2 | 1 | 34.385 | 16.115 | 14.115 |
| 3 | 0.8 | 37.752 | 2.085 | 24.777 |

The spaces d change between the positions. Their numbers are those of the patent.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.3 | 1.7552 / 27.51 | element 1, patent surface 23 |
| 2 | 139.516 | 5.7 | 1.48749 / 70.21 | element 2, patent surface 22 |
| 3 | -54.286 | 0.5 | air | patent surface 21 |
| 4 | infinity | 3.5 | 1.48749 / 70.21 | element 3, patent surface 20 |
| 5 | -134.08 | d18 | air | patent surface 19 |
| 6 | 94.281 | 5.6 | 1.618 / 63.39 | element 4, patent surface 18 |
| 7 | -69.577 | 4 | 1.80518 / 25.43 | element 5, patent surface 17 |
| 8 | -150.935 | d15 | air | patent surface 16 |
| 9 | 16.28 | 4.6 | 1.7495 / 35.27 | element 6, patent surface 15 |
| 10 | -27.718 | 2.7 | 1.53172 / 48.91 | element 7, patent surface 14 |
| 11 | 15.482 | 3.362 | air | patent surface 13 |
| 12 | -19.11 | 2 | 1.7552 / 27.51 | element 8, patent surface 12 |
| 13 | 19.11 | d10 | air | patent surface 11 |
| 14 | 78.37 | 2.4 | 1.7552 / 27.51 | element 9, patent surface 10 |
| 15 | 29.857 | 5.3 | 1.48749 / 70.21 | element 10, patent surface 9 |
| 16 | -36.574 | 0.579 | air | patent surface 8 |
| 17 | 34.901 | 3.4 | 1.713 / 53.84 | element 11, patent surface 7 |
| 18 | 149.6 | 53.64 | air | patent surface 6 |
| 19 | infinity | 30.354 | air | patent surface 5 |
| 20 | -73.84 | 4 | 1.7552 / 27.51 | element 12, patent surface 4 |
| 21 | 99.22 | 5.9 | 1.60311 / 60.7 | element 13, patent surface 3 |
| 22 | -34.779 | -52.832 | air | patent surface 2 |
| 23 | infinity | -0.00244 | air | patent surface 1, to the paraxial image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification, absolute value, object at the given distance | position 1 | 2 |  | 0.02 | printed | printed magnification 0.5 from the object to the image, here the other way round |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 1 |  | 0.005 | printed | printed magnification 1 from the object to the image, here the other way round |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.8 |  | 0.0032 | printed | printed magnification 1.25 from the object to the image, here the other way round |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed magnification follows from
  it, within 0.6 %.
