# Relay-type finder for a small display, with gradient glass, embodiment 3

- lens: US5523885A/embodiment-3
- source: US5523885A
- example: Embodiment 3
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
| 2 | 322.0399 | 2.2567 | 1.51633/64.15 |  |
| 3 | -17.6038 | 36.6 | air |  |
| 4 | 18.77 | 3.0115 | 1.77250/49.66 |  |
| 5 | -66.0501 | 14.7686 | air |  |
| 6 | 72.7993 | 7.8643 | gradient 1 |  |
| 7 | 14.3316 | 1.315 | air |  |
| 8 | -5.1015 | 10.6871 | gradient 2 |  |
| 9 | -21.6769 | 4.8079 | air |  |
| 10 | 13 | 2.1331 | 1.60311/60.70 |  |
| 11 | infinity | 12.1 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.7725 | -4.5375E-03 | 1.294E-05 |
| 1 | 0.4861 | 1.78336 | -4.6419E-03 | 2.0803E-05 |
| 1 | 0.6563 | 1.7678 | -4.4928E-03 | 9.5702E-06 |
| 2 | 0.5876 | 1.7725 | -4.9984E-03 | 1.2366E-05 |
| 2 | 0.4861 | 1.78336 | -4.9522E-03 | 1.0471E-05 |
| 2 | 0.6563 | 1.7678 | -5.0182E-03 | 1.3178E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.5 | mm | 0.074 | printed | heading of embodiment 3 |
| bf | paraxial image from the last surface of the table |  | 12.1 | mm | 0.1 | printed | heading of embodiment 3 |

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
