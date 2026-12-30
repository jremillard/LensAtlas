# Wide-angle lens with one gradient-glass lens, embodiment 2

- lens: US5313328A/embodiment-2
- source: US5313328A
- example: Embodiment 2
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.0
- f_number: 2.0
- half_field_deg: 31.65
- wavelength_um: 0.5876
- reading: AI

## Description

A retrofocus lens for a 35 mm camera. Its front lens is made of gradient glass, whose surfaces and
whose material act against each other: the lens has hardly any power, but it corrects the
aberrations of the others. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.65 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.5608 | 2.8931 | gradient 1 |  |
| 2 | 16 | 11.2628 | air |  |
| 3 | 30.4147 | 9.511 | 1.80440/39.58 |  |
| 4 | -16.3107 | 1.8137 | 1.68893/31.08 |  |
| 5 | -148.2873 | 1.483 | air |  |
| 6 | infinity | 4.4965 | air | stop |
| 7 | -18.5928 | 4.5598 | 1.76182/26.52 |  |
| 8 | 72.4994 | 1.5059 | air |  |
| 9 | -91.6156 | 3.0843 | 1.75700/47.87 |  |
| 10 | -18.4586 | 0.1 | air |  |
| 11 | 176.1595 | 1.859 | 1.75700/47.87 |  |
| 12 | -65.2844 | 38.55977 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.60311 | -3.3262E-04 | 1.6532E-06 | -3.6645E-09 |
| 1 | 0.4861 | 1.61002 | -3.4426E-04 | 1.7111E-06 | -3.7928E-09 |
| 1 | 0.6563 | 1.60008 | -3.2763E-04 | 1.6284E-06 | -3.6095E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | heading of embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
