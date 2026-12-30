# Fast normal lens with gradient glass, f = 50 mm, embodiment 1

- lens: US5172272A/embodiment-1
- source: US5172272A
- example: Embodiment 1
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.0
- f_number: 2.0
- half_field_deg: 23.4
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
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.4 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.7637 | 3.6752 | 1.77250/49.66 |  |
| 2 | 123.2553 | 0.12 | air |  |
| 3 | 24.6616 | 3.5143 | 1.84666/23.78 |  |
| 4 | 18.4892 | 3.3 | air |  |
| 5 | infinity | 3.9103 | air | stop |
| 6 | -28.8164 | 2.0324 | 1.80518/25.43 |  |
| 7 | 255.8104 | 1.1824 | air |  |
| 8 | -222.2085 | 14.7767 | gradient 1 |  |
| 9 | -58.4287 | 37.51157 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.741 | -9.304E-04 | -3.1461E-07 |
| 1 | 0.4861 | 1.7508 | -9.4487E-04 | -3.195E-07 |
| 1 | 0.6563 | 1.73673 | -9.242E-04 | -3.1251E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | heading of embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
