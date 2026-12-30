# Relay-type finder for a small display, with gradient glass, embodiment 6

- lens: US5523885A/embodiment-6
- source: US5523885A
- example: Embodiment 6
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
| 2 | 17.7041 | 2.5539 | 1.51633/64.15 |  |
| 3 | -85.8615 | 36.6 | air |  |
| 4 | 26.7421 | 2.9524 | gradient 1 |  |
| 5 | -56.64 | 20.9987 | air |  |
| 6 | 10.833 | 2.3928 | 1.61700/62.79 |  |
| 7 | 142.883 | 4.6684 | air |  |
| 8 | -5.3707 | 3.838 | 1.84666/23.78 |  |
| 9 | 14.122 | 1.1628 | air |  |
| 10 | -21.6341 | 2.3063 | 1.69680/55.52 |  |
| 11 | -6.9099 | 0.8034 | air |  |
| 12 | 33.0982 | 4.495 | 1.61700/62.79 |  |
| 13 | -10.6356 | 18.9903 | air |  |
| 14 | 12.0422 | 1.8018 | 1.49216/57.50 |  |
| 15 | infinity | 2.1 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.7725 | 2.872E-04 | -3.9076E-06 |
| 1 | 0.4861 | 1.78336 | 2.8318E-04 | -3.8529E-06 |
| 1 | 0.6563 | 1.7678 | 2.8892E-04 | -3.931E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15 | mm | 0.06 | printed | heading of embodiment 6 |
| bf | paraxial image from the last surface of the table |  | 2.1 | mm | 0.1 | printed | heading of embodiment 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the radius of surface 8 (9 in the table below) as -14.122. With it neither the
  focal length nor the printed image distance follows. The very similar embodiment 7 has 14.3246
  here. With 14.122 they do, so this is taken for a misprint and corrected here.
- The finder is set to -1 dioptre: the eye sees the picture at a distance of 1 m. That is why the
  object distance here is -1000 mm. With it the printed image distances follow, for an object at
  infinity they would be about 0.3 mm longer.
- The table runs from the eye, as in the patent, which measures the finder in this direction.
  Surface 1 is the eye point, 15 mm before the first lens, with a pupil of 4 mm. So the surface
  numbers are one higher than in the patent.
- The patent prints the focal length with a minus sign, because the finder forms an intermediate
  image.
- The table was read by an AI from the text of the patent and traced before it was taken.
