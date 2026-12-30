# Fast normal lens with gradient glass, f = 50 mm, embodiment 7

- lens: US5172272A/embodiment-7
- source: US5172272A
- example: Embodiment 7
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.0
- f_number: 2.0
- half_field_deg: 23.5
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
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.5 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.4902 | 5.1 | 1.77250/49.66 |  |
| 2 | 113.9112 | 0.12 | air |  |
| 3 | 39.2526 | 1.5752 | gradient 1 |  |
| 4 | 17.4149 | 6 | air |  |
| 5 | -24.7166 | 15.1871 | gradient 2 |  |
| 6 | -99.1535 | 1.18 | air |  |
| 7 | infinity | 36.27917 | air | stop |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.78472 | 5.6978E-04 | 1.1636E-06 |
| 1 | 0.4861 | 1.80652 | 5.864E-04 | 1.1975E-06 |
| 1 | 0.6563 | 1.77596 | 5.6266E-04 | 1.149E-06 |
| 2 | 0.5876 | 1.741 | -1.0765E-03 | 6.7009E-07 |
| 2 | 0.4861 | 1.7508 | -1.0916E-03 | 6.7947E-07 |
| 2 | 0.6563 | 1.73673 | -1.0701E-03 | 6.6607E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | heading of embodiment 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
