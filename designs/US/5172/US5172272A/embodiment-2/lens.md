# Fast normal lens with gradient glass, f = 50 mm, embodiment 2

- lens: US5172272A/embodiment-2
- source: US5172272A
- example: Embodiment 2
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.0
- f_number: 1.8
- half_field_deg: 23.2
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
- Half field: 23.2 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.0686 | 4.1 | 1.77250/49.66 |  |
| 2 | 138.3484 | 0.12 | air |  |
| 3 | 24.5799 | 2.9061 | gradient 1 |  |
| 4 | 18.4997 | 3.8 | air |  |
| 5 | infinity | 3.3519 | air | stop |
| 6 | -28.445 | 1.9304 | 1.80518/25.43 |  |
| 7 | 258.8246 | 1.1824 | air |  |
| 8 | -91.4787 | 12.2516 | gradient 2 |  |
| 9 | -52.1877 | 37.50077 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.78472 | 4.1051E-04 | 4.7921E-07 |
| 1 | 0.4861 | 1.80652 | 4.2357E-04 | 4.9446E-07 |
| 1 | 0.6563 | 1.77596 | 4.0491E-04 | 4.7268E-07 |
| 2 | 0.5876 | 1.741 | -1.1815E-03 | -4.2322E-07 |
| 2 | 0.4861 | 1.7508 | -1.1999E-03 | -4.298E-07 |
| 2 | 0.6563 | 1.73673 | -1.1737E-03 | -4.2039E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | heading of embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
