# Nearly symmetric lens with four gradient-glass lenses, embodiment 3

- lens: US5117308A/embodiment-3
- source: US5117308A
- example: Embodiment 3
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 50.0
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens for the 35 mm format, made of only two pairs of lenses around the stop. All four
lenses are made of gradient glass, which replaces the many lenses of a double Gauss lens. From
Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.4113 | 6.5873 | gradient 1 |  |
| 2 | 56.3372 | 11.0026 | gradient 2 |  |
| 3 | 42.0864 | 2.0314 | air |  |
| 4 | infinity | 1.9472 | air | stop |
| 5 | -34.4275 | 10.8626 | gradient 2 |  |
| 6 | -41.7402 | 7.6059 | gradient 1 |  |
| 7 | -131.651 | 33.36533 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.69895 | 1.0546E-03 | 3.6272E-07 | 1.464E-09 |
| 1 | 0.4861 | 1.71543 | 1.1323E-03 | 3.6272E-07 | 1.464E-09 |
| 1 | 0.6563 | 1.69223 | 1.0213E-03 | 3.6272E-07 | 1.464E-09 |
| 2 | 0.5876 | 1.74 | -1.6728E-03 | -3.4967E-07 | 6.539E-10 |
| 2 | 0.4861 | 1.75652 | -1.7314E-03 | -3.4967E-07 | 6.539E-10 |
| 2 | 0.6563 | 1.73318 | -1.6478E-03 | -3.4967E-07 | 6.539E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.5 | printed | heading of embodiment 3 (tolerance: the rounding of the printed value) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
