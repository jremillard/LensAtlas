# Camera lens, 8 elements, 1 mm, f/1.24

- lens: US6038085A/embodiment-1
- source: US6038085A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.24
- half_field_deg: 60.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Super wide angle lens". It has 8
elements with spherical surfaces only. The focal length is 1 mm at f/1.24, with a half field of 60.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.273 | 0.593 | 1.7725 / 49.6 | element 1 |
| 2 | 2.676 | 1.036 | air |  |
| 3 | 8.135 | 0.663 | 1.7725 / 49.6 | element 2 |
| 4 | 1.964 | 2.698 | air |  |
| 5 | -9.704 | 0.628 | 1.8061 / 40.9 | element 3 |
| 6 | 6.696 | 1.343 | 1.84666 / 23.8 | element 4 |
| 7 | -5.864 | 0.872 | air |  |
| 8 | infinity | 1.374 | air | stop |
| 9 | 10.535 | 0.419 | 1.84666 / 23.8 | element 5 |
| 10 | 2.619 | 1.867 | 1.54814 / 45.8 | element 6 |
| 11 | -4.9 | 0.052 | air |  |
| 12 | 4.449 | 0.419 | 1.84666 / 23.8 | element 7 |
| 13 | 2.315 | 1.985 | 1.7725 / 49.6 | element 8 |
| 14 | -7.807 | 1.657 | air |  |
| 15 | infinity | 1.744 | 1.5168 / 64.2 |  |
| 16 | infinity | -0.0002 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06038085-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
