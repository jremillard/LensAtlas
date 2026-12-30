# Television camera extender 1.302x, 7 elements with 2 glass blocks, embodiment 3

- lens: US6813089B2/embodiment-3
- source: US6813089B2
- example: Embodiment 3 in text.md
- type: rear converter
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 103.69
- numerical_aperture: 0.2943
- wavelength_um: 0.5876
- reading: AI

## Description

A lens group by Fuji Photo Optical Co., Ltd. that is put between a photographic lens and the camera
and makes the focal length 1.302 times longer. It has spherical surfaces only. The last two glass
blocks are the color prism and a filter.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: -667.036 in front of surface 1.
- Numerical aperture at the object 0.2943.
- Field: image heights up to 5.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d16 |
|---|---|---|---|
| 1 | 103.69 | -40.0362 | 10.46654 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.3 | air |  |
| 2 | 135.997 | 2 | 1.88299 / 40.7 | element 1 |
| 3 | 29.301 | 3.83 | air |  |
| 4 | -399.403 | 2 | 1.88299 / 40.7 | element 2 |
| 5 | 23.107 | 6.66 | 1.80517 / 25.4 | element 3 |
| 6 | -124.22 | 6.67 | air |  |
| 7 | -38.954 | 1.5 | 1.834 / 37.1 | element 4 |
| 8 | 246.709 | 3.65 | air |  |
| 9 | 102.576 | 6.56 | 1.788 / 47.3 | element 5 |
| 10 | -46.082 | 0.2 | air |  |
| 11 | 35.886 | 11.07 | 1.48749 / 70.2 | element 6 |
| 12 | -48.923 | 2 | 1.80809 / 22.8 | element 7 |
| 13 | -140.562 | 0 | air |  |
| 14 | infinity | 33 | 1.58266 / 46.4 | element 8 |
| 15 | infinity | 13.2 | 1.51632 / 64 | element 9 |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | 1.302 |  | 0.003 | printed | table 3 in text.md |
| bf | image from the last surface | object distance that gives the printed magnification | 10.49 | mm | 0.05 | printed | table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is negative: the photographic lens in front makes an image behind surface 1.
  The patent does not print this distance; it was calculated from the printed magnification. The
  image then falls on the printed place, which checks the table. Surface 1 is the plane from which
  the table starts.
- Stop: table 6 of the patent prints where the exit pupil of the photographic lens lies, +627 mm
  from its image. That is the stop here (it lies far behind the lens). Check: this lens makes an
  image of it 119.8 mm behind the picture; the table prints 120.
- Aperture: the patent prints the F-number of the whole, 2.212. The numerical aperture at the object
  was calculated from it and the magnification, 1.302 / (2 x 2.212).
- The table was read by an AI from the text of the patent and traced before it was taken.
