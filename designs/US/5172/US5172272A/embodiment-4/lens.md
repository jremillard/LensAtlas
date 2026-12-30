# Fast normal lens with gradient glass, f = 50 mm, embodiment 4

- lens: US5172272A/embodiment-4
- source: US5172272A
- example: Embodiment 4
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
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
| 1 | 24.5365 | 3.6 | 1.77250/49.66 |  |
| 2 | 58.3226 | 0.12 | air |  |
| 3 | 25.8685 | 4.1247 | 1.80518/25.43 |  |
| 4 | 18.5546 | 6.4334 | air | asphere |
| 5 | -33.5683 | 1.5088 | 1.80518/25.43 |  |
| 6 | 107.562 | 1.073 | air |  |
| 7 | 672.1241 | 10.8926 | gradient 1 |  |
| 8 | -71.6576 | 0.2005 | air |  |
| 9 | infinity | 37.50074 | air | stop |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 2.9246E-06 | 7.4303E-09 | -5.4336E-11 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.741 | -1.3378E-03 | -7.7545E-07 |
| 1 | 0.4861 | 1.7508 | -1.3586E-03 | -7.8751E-07 |
| 1 | 0.6563 | 1.73673 | -1.3289E-03 | -7.7028E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | heading of embodiment 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
