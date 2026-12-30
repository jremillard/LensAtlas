# Television camera extender 1.5x, 7 elements with 2 glass blocks, embodiment 4

- lens: US6813089B2/embodiment-4
- source: US6813089B2
- example: Embodiment 4 in text.md
- type: rear converter
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 153.84
- numerical_aperture: 0.3391
- wavelength_um: 0.5876
- reading: AI

## Description

A lens group by Fuji Photo Optical Co., Ltd. that is put between a photographic lens and the camera
and makes the focal length 1.5 times longer. It has spherical surfaces only. The last two glass
blocks are the color prism and a filter.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: -667.027 in front of surface 1.
- Numerical aperture at the object 0.3391.
- Field: image heights up to 5.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d16 |
|---|---|---|---|
| 1 | 153.84 | -40.0266 | 10.43717 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.3 | air |  |
| 2 | 69.477 | 2 | 1.88299 / 40.7 | element 1 |
| 3 | 29.995 | 4.08 | air |  |
| 4 | 139.669 | 2 | 1.88299 / 40.7 | element 2 |
| 5 | 19.793 | 5.91 | 1.80517 / 25.4 | element 3 |
| 6 | 195.899 | 6.77 | air |  |
| 7 | -40.425 | 1.5 | 1.834 / 37.1 | element 4 |
| 8 | 200.508 | 7.87 | air |  |
| 9 | 136.576 | 5.04 | 1.788 / 47.3 | element 5 |
| 10 | -69.407 | 0.2 | air |  |
| 11 | 38.415 | 10.36 | 1.48749 / 70.2 | element 6 |
| 12 | -49.943 | 2 | 1.80809 / 22.8 | element 7 |
| 13 | -96.262 | 0 | air |  |
| 14 | infinity | 33 | 1.58266 / 46.4 | element 8 |
| 15 | infinity | 13.2 | 1.51632 / 64 | element 9 |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | 1.5 |  | 0.003 | printed | table 4 in text.md |
| bf | image from the last surface | object distance that gives the printed magnification | 10.49 | mm | 0.05 | printed | table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is negative: the photographic lens in front makes an image behind surface 1.
  The patent does not print this distance; it was calculated from the printed magnification. The
  image then falls on the printed place, which checks the table. Surface 1 is the plane from which
  the table starts.
- Stop: table 6 of the patent prints where the exit pupil of the photographic lens lies, +627 mm
  from its image. That is the stop here (it lies far behind the lens). Check: this lens makes an
  image of it 198.3 mm behind the picture; the table prints 198.
- Aperture: the patent prints the F-number of the whole, 2.212. The numerical aperture at the object
  was calculated from it and the magnification, 1.5 / (2 x 2.212).
- The table was read by an AI from the text of the patent and traced before it was taken.
