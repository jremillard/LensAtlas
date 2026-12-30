# Camera lens with gradient glass and an ordinary lens against its color error, embodiment 2

- lens: US5995295A/embodiment-2
- source: US5995295A
- example: Embodiment 2
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.88
- f_number: 3.5
- half_field_deg: 14.3
- wavelength_um: 0.5876
- reading: AI

## Description

A small camera lens of only two elements. The gradient glass does most of the focusing, and a lens
of ordinary glass corrects its color error. From Olympus.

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
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.3 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.1312 | 1.8 | 1.84666/23.78 |  |
| 2 | 4.3922 | 0.5 | air | asphere |
| 3 | infinity | 8 | gradient 1 |  |
| 4 | infinity | 1 | 1.51633/64.15 |  |
| 5 | infinity | 2.626099 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -6.3278E-03 | 3.8524E-03 | -1.2709E-03 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.75 | -1.9934E-02 | -2.8601E-05 |
| 1 | 0.4861 | 1.76167 | -2.0005E-02 | -2.8703E-05 |
| 1 | 0.6563 | 1.745 | -1.9904E-02 | -2.8557E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.88 | mm | 0.0195 | printed | heading of embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it on the object side of the first lens, without a distance. The front
  surface is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
