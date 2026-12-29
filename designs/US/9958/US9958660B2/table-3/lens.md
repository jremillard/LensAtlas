# Microscope relay lens, 14 elements

- lens: US9958660B2/table-3
- source: US9958660B2
- example: Table 3
- type: microscope relay lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- magnification: 0.285714 to 1.5873
- wavelength_um: 0.5876
- reading: program

## Description

A microscope relay lens by OLYMPUS CORPORATION from the patent "Imaging apparatus including variable
power relay optical system". It has 14 elements with spherical surfaces only. The magnification from
the object to the image goes from 0.63 to 3.5. It takes the image of another lens and forms it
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
- Specimen: at the last surface, where the paraxial focus is.

| position | magnification | object distance | d12 | d17 | d19 |
|---|---|---|---|---|---|
| 1 | 1.5873 | 63.278 | 3.403 | 15.855 | 38.414 |
| 2 | 1 | 75.3 | 12.115 | 10.392 | 23.143 |
| 3 | 0.285714 | 60.363 | 48.585 | 2.76 | 9.241 |

The spaces d change between the positions. Their numbers are those of the patent.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.031 | 3 | 1.755 / 52.32 | element 1, patent surface 25 |
| 2 | 29.158 | 9 | 1.59522 / 67.74 | element 2, patent surface 24 |
| 3 | -48.065 | 1 | air | patent surface 23 |
| 4 | 49.109 | 6 | 1.59522 / 67.74 | element 3, patent surface 22 |
| 5 | -294.811 | 3 | 1.8081 / 22.76 | element 4, patent surface 21 |
| 6 | 113.791 | d19 | air | patent surface 20 |
| 7 | 27.256 | 4 | 1.48749 / 70.23 | element 5, patent surface 19 |
| 8 | 249.961 | d17 | air | patent surface 18 |
| 9 | -98.85 | 3.5 | 1.70154 / 41.24 | element 6, patent surface 17 |
| 10 | -13.404 | 1.4 | 1.51633 / 64.14 | element 7, patent surface 16 |
| 11 | 29.071 | 1.953 | air | patent surface 15 |
| 12 | -15.605 | 1.4 | 1.48749 / 70.23 | element 8, patent surface 14 |
| 13 | 23.037 | d12 | air | patent surface 13 |
| 14 | 50.476 | 2.5 | 1.8 / 29.84 | element 9, patent surface 12 |
| 15 | 18.521 | 6.5 | 1.43875 / 94.93 | element 10, patent surface 11 |
| 16 | -28.342 | 0.4 | air | patent surface 10 |
| 17 | 24.876 | 5.5 | 1.59522 / 67.74 | element 11, patent surface 9 |
| 18 | -78.025 | 30.921 | air | patent surface 8 |
| 19 | infinity | 25.8 | air | patent surface 7 |
| 20 | -17.152 | 3.8 | 1.7725 / 49.6 | element 12, patent surface 6 |
| 21 | -81.428 | 6.8 | 1.59522 / 67.74 | element 13, patent surface 5 |
| 22 | -23.036 | 1 | air | patent surface 4 |
| 23 | 455.213 | 5.2 | 1.497 / 81.54 | element 14, patent surface 3 |
| 24 | -91.042 | -57.132 | air | patent surface 2 |
| 25 | infinity | 0 | air | patent surface 1, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification, absolute value, object at the given distance | position 1 | 1.5873 |  | 0.0126 | printed | printed magnification 0.63 from the object to the image, here the other way round |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 1 |  | 0.005 | printed | printed magnification 1 from the object to the image, here the other way round |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.285714 |  | 0.00286 | printed | printed magnification 3.5 from the object to the image, here the other way round |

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
