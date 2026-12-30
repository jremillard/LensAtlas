# Small camera lens with a mirror and one gradient-glass lens, embodiment 45

- lens: US5973850A/embodiment-45
- source: US5973850A
- example: Embodiment 45
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- f_number: 2.8
- half_field_deg: 29.8
- wavelength_um: 0.5876
- reading: AI

## Description

A small camera lens whose light path is folded by a reflecting surface, so that it fits in a thin
device. The long rear lens is made of gradient glass. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.8 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.4658 | 0.9 | 1.72916/54.68 |  |
| 2 | 1.9642 | 1 | air |  |
| 3 | infinity | 1.8004 | 1.52542/55.78 | stop |
| 4 | infinity | 2.4999 | 1.52542/55.78 |  |
| 5 | -3.208 | 1.2553 | air |  |
| 6 | infinity | 1.5226 | air | stop |
| 7 | infinity | 10.1277 | gradient 1 |  |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.19 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.67 | -9.1652E-03 | 6.7452E-05 |
| 1 | 0.4861 | 1.68042 | -9.0817E-03 | 6.7452E-05 |
| 1 | 0.6563 | 1.66553 | -9.201E-03 | 6.7452E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.05 | printed | heading of embodiment 45 (tolerance: the rounding of the printed value) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the radii behind the reflecting surface with the sign that follows the light
  after the reflection. The table here is unfolded, so surface 5 is given the other sign. Only then
  do the printed focal length and image distance follow.
- The reflecting surface is drawn as a plane inside the unfolded path. It has no effect on the focal
  length or the image.
- The patent focuses on an object at 100 mm by setting d2 to 1.1694.
- The table was read by an AI from the text of the patent and traced before it was taken.
