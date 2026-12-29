# Microscope relay lens, 14 elements

- lens: US9958660B2/table-5
- source: US9958660B2
- example: Table 5
- type: microscope relay lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- magnification: 0.27248 to 1.5873
- wavelength_um: 0.5876
- reading: program

## Description

A microscope relay lens by OLYMPUS CORPORATION from the patent "Imaging apparatus including variable
power relay optical system". It has 14 elements with spherical surfaces only. The magnification from
the object to the image goes from 0.63 to 3.67. It takes the image of another lens and forms it
again, larger or smaller. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light goes from the image to the object here. The patent lists the surfaces from the object, so
  the order is turned round here and all radii have the other sign. The remarks have the surface
  numbers of the patent.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1 mm for drawings.
- Field: object heights up to 10.
- Image plane: the last thickness is calculated, the paraxial image at position 1.

| position | magnification | object distance | d12 | d17 | d19 |
|---|---|---|---|---|---|
| 1 | 1.5873 | 61.0335 | 4.0804 | 15.449 | 37.1624 |
| 2 | 1 | 72.014 | 12.124 | 10.318 | 23.27 |
| 3 | 0.27248 | 57.654 | 48.319 | 3.114 | 8.638 |

The spaces d change between the positions. Their numbers are those of the patent.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.315 | 3 | 1.755 / 52.32 | element 1, patent surface 25 |
| 2 | 29.087 | 9 | 1.59522 / 67.74 | element 2, patent surface 24 |
| 3 | -45.693 | 1 | air | patent surface 23 |
| 4 | 50.094 | 6 | 1.59522 / 67.74 | element 3, patent surface 22 |
| 5 | -140.417 | 3 | 1.8081 / 22.76 | element 4, patent surface 21 |
| 6 | 204.038 | d19 | air | patent surface 20 |
| 7 | 31.83 | 4 | 1.48749 / 70.23 | element 5, patent surface 19 |
| 8 | 175.313 | d17 | air | patent surface 18 |
| 9 | -283.334 | 3.5 | 1.70154 / 41.24 | element 6, patent surface 17 |
| 10 | -14.478 | 1.4 | 1.51633 / 64.14 | element 7, patent surface 16 |
| 11 | 23.311 | 2.199 | air | patent surface 15 |
| 12 | -14.814 | 1.4 | 1.48749 / 70.23 | element 8, patent surface 14 |
| 13 | 26.68 | d12 | air | patent surface 13 |
| 14 | 56.807 | 2.5 | 1.8 / 29.84 | element 9, patent surface 12 |
| 15 | 20.622 | 6.5 | 1.43875 / 94.93 | element 10, patent surface 11 |
| 16 | -27.302 | 0.4 | air | patent surface 10 |
| 17 | 26.939 | 5.5 | 1.59522 / 67.74 | element 11, patent surface 9 |
| 18 | -72.475 | 30.614 | air | patent surface 8 |
| 19 | infinity | 27.5 | air | patent surface 7 |
| 20 | -19.149 | 3.8 | 1.7725 / 49.6 | element 12, patent surface 6 |
| 21 | -77.152 | 6.8 | 1.59522 / 67.74 | element 13, patent surface 5 |
| 22 | -29.1 | 1 | air | patent surface 4 |
| 23 | -146.65 | 5.2 | 1.497 / 81.54 | element 14, patent surface 3 |
| 24 | -49.394 | -53.089 | air | patent surface 2 |
| 25 | infinity | 0.00411 | air | patent surface 1, to the paraxial image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification, absolute value, object at the given distance | position 1 | 1.5873 |  | 0.0126 | printed | printed magnification 0.63 from the object to the image, here the other way round |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 1 |  | 0.005 | printed | printed magnification 1 from the object to the image, here the other way round |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.27248 |  | 0.00109 | printed | printed magnification 3.67 from the object to the image, here the other way round |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed magnification follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to this height on the camera, but only up to 5.5 at
  position 1. The light is traced from there here, as in the plots of the patent, so the camera is
  the object.
- Aperture: the plots of the patent are labelled with a numerical aperture of 0.040, without saying
  on which side.
