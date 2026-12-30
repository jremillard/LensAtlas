# Relay-type finder for a small display, with gradient glass, embodiment 2

- lens: US5523885A/embodiment-2
- source: US5523885A
- example: Embodiment 2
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
| 2 | 38.8923 | 2.5004 | 1.51633/64.15 |  |
| 3 | -29.5956 | 36.6 | air |  |
| 4 | 27.272 | 3.6148 | 1.77250/49.66 |  |
| 5 | -17863.2531 | 24.4753 | air |  |
| 6 | 76.2891 | 7.2469 | gradient 1 |  |
| 7 | 21.3266 | 3.647 | air |  |
| 8 | -9.0426 | 8.8167 | gradient 2 |  |
| 9 | -20.6785 | 16.4286 | air |  |
| 10 | 13 | 2.3998 | 1.60311/60.70 |  |
| 11 | infinity | 1.4 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.7725 | -4.1887E-03 | 1.2959E-05 |
| 1 | 0.4861 | 1.78336 | -4.2394E-03 | 1.2052E-05 |
| 1 | 0.6563 | 1.7678 | -4.167E-03 | 1.3348E-05 |
| 2 | 0.5876 | 1.7725 | -4.7863E-03 | 7.9548E-06 |
| 2 | 0.4861 | 1.78336 | -4.7798E-03 | 8.4701E-06 |
| 2 | 0.6563 | 1.7678 | -4.7891E-03 | 7.734E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.5 | mm | 0.074 | printed | heading of embodiment 2 |
| bf | paraxial image from the last surface of the table |  | 1.4 | mm | 0.1 | printed | heading of embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints N40 of the d line of the second gradient glass as 0.79548 x 10^-1. The C and F
  lines have 10^-5, which is used here.
- The finder is set to -1 dioptre: the eye sees the picture at a distance of 1 m. That is why the
  object distance here is -1000 mm. With it the printed image distances follow, for an object at
  infinity they would be about 0.3 mm longer.
- The table runs from the eye, as in the patent, which measures the finder in this direction.
  Surface 1 is the eye point, 15 mm before the first lens, with a pupil of 4 mm. So the surface
  numbers are one higher than in the patent.
- The patent prints the focal length with a minus sign, because the finder forms an intermediate
  image.
- The table was read by an AI from the text of the patent and traced before it was taken.
