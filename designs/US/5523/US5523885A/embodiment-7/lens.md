# Relay-type finder for a small display, with gradient glass, embodiment 7

- lens: US5523885A/embodiment-7
- source: US5523885A
- example: Embodiment 7
- type: viewfinder
- elements: 7
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.0
- wavelength_um: 0.5876
- reading: AI

## Description

A finder that shows the picture of a small display to the eye. A relay lens first makes an image of
the display, and an eyepiece enlarges it. The gradient glass keeps the relay short. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: 4.
- Field: not given in the text.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 15 | air | stop |
| 2 | 31.7226 | 2.5656 | gradient 1 |  |
| 3 | -20.9652 | 36.6 | air |  |
| 4 | 27.3989 | 2.9053 | 1.77250/49.66 |  |
| 5 | -50.5415 | 20.8212 | air |  |
| 6 | 11.6501 | 2.537 | 1.61700/62.79 |  |
| 7 | 58.3263 | 4.746 | air |  |
| 8 | -5.7579 | 3.8384 | 1.84666/23.78 |  |
| 9 | 14.3246 | 1.1636 | air |  |
| 10 | -15.4455 | 2.3102 | 1.69680/55.52 |  |
| 11 | -7.0788 | 0.8034 | air |  |
| 12 | 31.9416 | 4.4925 | 1.61700/62.79 |  |
| 13 | -10.5591 | 19.5425 | air |  |
| 14 | 21.7249 | 1.8018 | 1.49216/57.50 |  |
| 15 | infinity | 4.9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.51633 | -4.5125E-05 | -9.3142E-06 |
| 1 | 0.4861 | 1.5219 | -8.1139E-06 | -1.0577E-05 |
| 1 | 0.6563 | 1.51385 | -6.0987E-05 | -8.7728E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15 | mm | 0.06 | printed | heading of embodiment 7 |
| bf | paraxial image from the last surface of the table |  | 4.9 | mm | 0.1 | printed | heading of embodiment 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The finder is set to -1 dioptre: the eye sees the picture at a distance of 1 m. That is why the
  object distance here is -1000 mm. With it the printed image distances follow, for an object at
  infinity they would be about 0.3 mm longer.
- The table runs from the eye, as in the patent, which measures the finder in this direction.
  Surface 1 is the eye point, 15 mm before the first lens, with a pupil of 4 mm. So the surface
  numbers are one higher than in the patent.
- The patent prints the focal length with a minus sign, because the finder forms an intermediate
  image.
- The table was read by an AI from the text of the patent and traced before it was taken.
