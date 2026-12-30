# Nearly symmetric lens with four gradient-glass lenses, embodiment 2

- lens: US5117308A/embodiment-2
- source: US5117308A
- example: Embodiment 2
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 50.0
- f_number: 2.0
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
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | air | stop |
| 2 | 76.3867 | 10.9033 | gradient 1 |  |
| 3 | 54.3368 | 0.5 | air |  |
| 4 | 57.5152 | 5.6729 | gradient 2 |  |
| 5 | 38.0091 | 3.723 | air |  |
| 6 | -45.9308 | 5.6691 | gradient 2 |  |
| 7 | -49.2255 | 0.5 | air |  |
| 8 | -59.993 | 10.9495 | gradient 1 |  |
| 9 | -68.3182 | 34.50082 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.74 | -1.5514E-03 | 2.8806E-08 | 5.0835E-10 |
| 1 | 0.4861 | 1.75652 | -1.6056E-03 | 2.8806E-08 | 5.0835E-10 |
| 1 | 0.6563 | 1.73318 | -1.5281E-03 | 2.8806E-08 | 5.0835E-10 |
| 2 | 0.5876 | 1.68893 | 1.7865E-03 | 3.26E-09 | -8.6004E-10 |
| 2 | 0.4861 | 1.70465 | 1.9124E-03 | 3.26E-09 | -8.6004E-10 |
| 2 | 0.6563 | 1.68248 | 1.7325E-03 | 3.26E-09 | -8.6004E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.5 | printed | heading of embodiment 2 (tolerance: the rounding of the printed value) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
