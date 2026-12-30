# Fast normal lens with gradient glass, f = 50 mm, embodiment 3

- lens: US5172272A/embodiment-3
- source: US5172272A
- example: Embodiment 3
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.0
- f_number: 1.8
- half_field_deg: 23.7
- wavelength_um: 0.5876
- reading: AI

## Description

A standard lens for a 35 mm camera with only four lenses, where usual lenses of this speed have six.
The last lens is a thick one of gradient glass behind the stop; some embodiments have a second one
in front. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.7 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.2442 | 3.619 | 1.77250/49.66 |  |
| 2 | 63.331 | 0.12 | air |  |
| 3 | 28.7877 | 4.5537 | gradient 1 |  |
| 4 | 18.5304 | 6.1619 | air |  |
| 5 | -33.4071 | 1.6588 | 1.80518/25.43 |  |
| 6 | 2122.3857 | 1.0888 | air |  |
| 7 | -275.2555 | 11.0325 | gradient 2 |  |
| 8 | -69.6115 | 0.2005 | air |  |
| 9 | infinity | 37.49902 | air | stop |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.78472 | 4.0132E-05 | 6.326E-07 |
| 1 | 0.4861 | 1.80652 | 4.1409E-05 | 6.5272E-07 |
| 1 | 0.6563 | 1.77596 | 3.9585E-05 | 6.2397E-07 |
| 2 | 0.5876 | 1.741 | -1.2564E-03 | -5.3983E-07 |
| 2 | 0.4861 | 1.7508 | -1.2759E-03 | -5.4823E-07 |
| 2 | 0.6563 | 1.73673 | -1.248E-03 | -5.3623E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | heading of embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
