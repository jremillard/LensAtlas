# Relay-type finder for a small display, with gradient glass, embodiment 1

- lens: US5523885A/embodiment-1
- source: US5523885A
- example: Embodiment 1
- type: viewfinder
- elements: 5
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 18.5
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
| 2 | 22.132 | 2.5439 | 1.51633/64.15 |  |
| 3 | -58.8234 | 36.6 | air |  |
| 4 | 32.523 | 2.7031 | 1.77250/49.66 |  |
| 5 | -40.2897 | 19.5692 | air |  |
| 6 | 8.695 | 2.4836 | 1.60311/60.70 |  |
| 7 | -112.7537 | 4.6964 | air |  |
| 8 | -7.6862 | 3.6767 | 1.80518/25.43 |  |
| 9 | 34.7539 | 1.16 | air |  |
| 10 | 28.0047 | 24.2721 | gradient 1 |  |
| 11 | infinity | 5.9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.6968 | -2.8094E-03 | 4.5031E-06 |
| 1 | 0.4861 | 1.70552 | -2.8252E-03 | 4.3237E-06 |
| 1 | 0.6563 | 1.69297 | -2.8026E-03 | 4.58E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.5 | mm | 0.074 | printed | heading of embodiment 1 |
| bf | paraxial image from the last surface of the table |  | 5.9 | mm | 0.1 | printed | heading of embodiment 1 |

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
