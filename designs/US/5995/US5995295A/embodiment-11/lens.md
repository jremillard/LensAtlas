# Camera lens with gradient glass and an ordinary lens against its color error, embodiment 11

- lens: US5995295A/embodiment-11
- source: US5995295A
- example: Embodiment 11
- type: camera lens
- elements: 2
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.0
- f_number: 1.67
- half_field_deg: 17.5
- wavelength_um: 0.5876
- reading: AI

## Description

A small camera lens of only two elements. The gradient glass does most of the focusing, and a lens
of ordinary glass corrects its color error. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.5 degrees.
- Wavelengths: 0.4358, 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.8994 | 4.5 | 1.43875/94.97 |  |
| 2 | infinity | 0 | air | stop |
| 3 | infinity | 15.4727 | gradient 1 |  |
| 4 | infinity | 0.104943 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.6 | -9.92E-03 | 1.6991E-05 |
| 1 | 0.4358 | 1.61696 | -9.8651E-03 | 1.6991E-05 |
| 1 | 0.4861 | 1.60933 | -9.8852E-03 | 1.6991E-05 |
| 1 | 0.6563 | 1.596 | -9.9348E-03 | 1.6991E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.02 | printed | heading of embodiment 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
