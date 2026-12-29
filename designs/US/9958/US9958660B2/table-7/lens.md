# Microscope relay lens, 16 elements

- lens: US9958660B2/table-7
- source: US9958660B2
- example: Table 7
- type: microscope relay lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- magnification: 0.287356 to 1.5873
- wavelength_um: 0.5876
- reading: program

## Description

A microscope relay lens by OLYMPUS CORPORATION from the patent "Imaging apparatus including variable
power relay optical system". It has 16 elements with spherical surfaces only. The magnification from
the object to the image goes from 0.63 to 3.48. It takes the image of another lens and forms it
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

| position | magnification | object distance | d14 | d20 | d22 |
|---|---|---|---|---|---|
| 1 | 1.5873 | 63.796 | 5.133 | 28.58 | 32.378 |
| 2 | 1 | 76.974 | 12.793 | 16.33 | 23.79 |
| 3 | 0.287356 | 63.301 | 52.378 | 2.183 | 12.025 |

The spaces d change between the positions. Their numbers are those of the patent.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.616 | 3.2 | 1.755 / 52.32 | element 1, patent surface 28 |
| 2 | 31.39 | 9 | 1.603 / 65.44 | element 2, patent surface 27 |
| 3 | -48.806 | 1 | air | patent surface 26 |
| 4 | 55.86 | 6 | 1.603 / 65.44 | element 3, patent surface 25 |
| 5 | -55.86 | 2.8 | 1.738 / 32.26 | element 4, patent surface 24 |
| 6 | 164.406 | d22 | air | patent surface 23 |
| 7 | 44.483 | 3.5 | 1.43875 / 94.93 | element 5, patent surface 22 |
| 8 | 8115.61 | d20 | air | patent surface 21 |
| 9 | infinity | 3.2 | 1.738 / 32.26 | element 6, patent surface 20 |
| 10 | -20.648 | 1.5 | 1.59522 / 67.74 | element 7, patent surface 19 |
| 11 | 42.278 | 1.532 | air | patent surface 18 |
| 12 | -30.155 | 1.5 | 1.741 / 52.64 | element 8, patent surface 17 |
| 13 | 52.382 | 3 | 1.755 / 52.32 | element 9, patent surface 16 |
| 14 | 46.096 | d14 | air | patent surface 15 |
| 15 | infinity | 2.5 | 1.738 / 32.26 | element 10, patent surface 14 |
| 16 | 31.656 | 7 | 1.43875 / 94.93 | element 11, patent surface 13 |
| 17 | -31.656 | 0.5 | air | patent surface 12 |
| 18 | 41.888 | 5.5 | 1.43875 / 94.93 | element 12, patent surface 11 |
| 19 | -50.273 | 0.3 | air | patent surface 10 |
| 20 | 33.22 | 5 | 1.43875 / 94.93 | element 13, patent surface 9 |
| 21 | infinity | 33 | air | patent surface 8 |
| 22 | infinity | 34 | air | patent surface 7 |
| 23 | -13.682 | 5.5 | 1.755 / 52.32 | element 14, patent surface 6 |
| 24 | -107.961 | 10 | 1.603 / 65.44 | element 15, patent surface 5 |
| 25 | -28.324 | 2.5 | air | patent surface 4 |
| 26 | -58.102 | 6.5 | 1.43875 / 94.93 | element 16, patent surface 3 |
| 27 | -26.891 | -90.429 | air | patent surface 2 |
| 28 | infinity | -0.00356 | air | patent surface 1, to the paraxial image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification, absolute value, object at the given distance | position 1 | 1.5873 |  | 0.0126 | printed | printed magnification 0.63 from the object to the image, here the other way round |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 1 |  | 0.005 | printed | printed magnification 1 from the object to the image, here the other way round |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.287356 |  | 0.00115 | printed | printed magnification 3.48 from the object to the image, here the other way round |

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
