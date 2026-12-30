# Relay-type finder for a small display, with gradient glass, embodiment 5

- lens: US5523885A/embodiment-5
- source: US5523885A
- example: Embodiment 5
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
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
| 2 | -25.6657 | 2.7627 | 1.51633/64.15 |  |
| 3 | -11.0855 | 36.6 | air |  |
| 4 | 16.4631 | 3.1438 | 1.77250/49.66 |  |
| 5 | -70.2836 | 17.1692 | air |  |
| 6 | -36.5103 | 30.6173 | gradient 1 |  |
| 7 | 10.3821 | 0.5 | air |  |
| 8 | 13.0799 | 2.1644 | 1.60311/60.70 | asphere |
| 9 | infinity | 2.5 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 2.5713E-05 | 2.0427E-05 | 6.0023E-07 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.7725 | -3.0612E-03 | 3.0148E-05 |
| 1 | 0.4861 | 1.78336 | -3.0578E-03 | 2.9901E-05 |
| 1 | 0.6563 | 1.7678 | -3.0627E-03 | 3.0254E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.5 | mm | 0.074 | printed | heading of embodiment 5 |
| bf | paraxial image from the last surface of the table |  | 2.5 | mm | 0.1 | printed | heading of embodiment 5 |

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
