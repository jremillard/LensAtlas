# Symmetric relay lens for 1:1 with four gradient-glass lenses, embodiment 1

- lens: US5117308A/embodiment-1
- source: US5117308A
- example: Embodiment 1
- type: copying lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: finite
- numerical_aperture: 0.1
- focal_length_mm: 50.0
- wavelength_um: 0.5876
- reading: AI

## Description

A symmetric lens of two cemented pairs around the stop, for copying at natural size. All four lenses
are made of gradient glass, which replaces the many lenses of a double Gauss lens. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 82.65391 from surface 1.
- Stop: surface 4.
- Numerical aperture at the object 0.1.
- Field: image heights up to 21.6.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.5912 | 10.9223 | gradient 1 |  |
| 2 | 53.857 | 5.676 | gradient 2 |  |
| 3 | 43.5007 | 2.1521 | air |  |
| 4 | infinity | 2.1521 | air | stop |
| 5 | -43.5007 | 5.676 | gradient 2 |  |
| 6 | -53.857 | 10.9223 | gradient 1 |  |
| 7 | -69.5912 | 82.65391 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7185 | -1.565E-03 | 4.5677E-08 | 3.5604E-10 |
| 1 | 0.4861 | 1.73366 | -1.6198E-03 | 4.5677E-08 | 3.5604E-10 |
| 1 | 0.6563 | 1.71222 | -1.5416E-03 | 4.5677E-08 | 3.5604E-10 |
| 2 | 0.5876 | 1.72151 | 1.8041E-03 | 9.156E-08 | -1.8411E-10 |
| 2 | 0.4861 | 1.73904 | 1.9305E-03 | 9.156E-08 | -1.8411E-10 |
| 2 | 0.6563 | 1.71436 | 1.7501E-03 | 9.156E-08 | -1.8411E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.5 | printed | heading of embodiment 1 (tolerance: the rounding of the printed value) |
| magnification | magnification |  | -1 |  | 0.02 | printed | heading of embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives a numerical aperture of 0.1 on the object side, magnification 1, an image
  height of 21.6 and a half field of 12.2 degrees, but not the distances of object and image. They
  are calculated from the magnification: 82.65391 mm on both sides, two focal lengths from the
  principal points. An object height of 21.6 is then seen from the principal point at 12.2
  degrees, as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
