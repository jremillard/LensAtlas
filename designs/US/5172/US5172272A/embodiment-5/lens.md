# Fast normal lens with gradient glass, f = 50 mm, embodiment 5

- lens: US5172272A/embodiment-5
- source: US5172272A
- example: Embodiment 5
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
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.7 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.4987 | 3.7262 | 1.77250/49.66 |  |
| 2 | 53.599 | 0.12 | air |  |
| 3 | 30.5639 | 4.7253 | gradient 1 |  |
| 4 | 18.2815 | 6.7966 | air |  |
| 5 | -29.8273 | 1.6811 | 1.80518/25.43 |  |
| 6 | -113.093 | 11.0474 | gradient 2 |  |
| 7 | -73.2058 | 0.2005 | air |  |
| 8 | infinity | 37.50001 | air | stop |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.78472 | 1.4046E-04 | 7.5949E-07 |
| 1 | 0.4861 | 1.80652 | 1.4493E-04 | 7.8366E-07 |
| 1 | 0.6563 | 1.77596 | 1.3855E-04 | 7.4913E-07 |
| 2 | 0.5876 | 1.741 | -1.3699E-03 | -2.8791E-07 |
| 2 | 0.4861 | 1.7508 | -1.3912E-03 | -2.9238E-07 |
| 2 | 0.6563 | 1.73673 | -1.3608E-03 | -2.8599E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | heading of embodiment 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
