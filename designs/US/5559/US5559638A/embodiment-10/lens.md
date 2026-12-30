# Camera lens, 10 elements, 28.5 mm, f/2.04

- lens: US5559638A/embodiment-10
- source: US5559638A
- example: Embodiment 10 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.5
- f_number: 2.04
- half_field_deg: 37.69
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system #6". It has 10
elements with spherical surfaces only. The focal length is 28.5 mm at f/2.04, with a half field of
37.69 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Gradient glass: n(z) = N00 + N01 z + N02 z², where z is the distance behind the surface where the gradient
  begins.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.69 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.6592 | 2.26 | 1.804 / 46.57 | element 1 |
| 2 | 20.4921 | 7.7 | air |  |
| 3 | 211.8296 | 3.88 | 1.84666 / 23.78 | element 2 |
| 4 | -95.9704 | 1.8 | air |  |
| 5 | 29.3647 | 1.9 | 1.60311 / 60.7 | element 3 |
| 6 | 19.1964 | 7.5 | air |  |
| 7 | -31.9715 | 1.8 | 1.64769 / 33.8 | element 4 |
| 8 | 1251.1144 | 0.15 | air |  |
| 9 | 46.1488 | 6.6 | 1.804 / 46.57 | element 5 |
| 10 | -25.2018 | 2 | 1.80518 / 25.43 | element 6 |
| 11 | -35.0909 | 2.5001 | air |  |
| 12 | 34.4913 | 2.8 | 1.7725 / 49.66 | element 7 |
| 13 | 42.6899 | 7.1516 | air |  |
| 14 | infinity | 7.0081 | air | stop |
| 15 | -19.7529 | 1.5 | 1.80518 / 25.43 | element 8 |
| 16 | -235.9823 | 3.5028 | 1.83481 / 42.72 | element 9 |
| 17 | -41.422 | 0.15 | air |  |
| 18 | -183.3826 | 5.5974 | gradient 1 | element 10 |
| 19 | -25.774 | 37.1996 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.60311 |
| 1 | 0.5876 | N01 | 0.04976 |
| 1 | 0.5876 | N02 | -0.00033615 |
| 1 | 0.6563 | N00 | 1.60008 |
| 1 | 0.6563 | N01 | 0.049488 |
| 1 | 0.6563 | N02 | -0.00033413 |
| 1 | 0.4861 | N00 | 1.61002 |
| 1 | 0.4861 | N01 | 0.050393 |
| 1 | 0.4861 | N02 | -0.00034042 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.5 | mm | 0.02 | printed | Embodiment 10 in text.md |
| f_rear | focal length of the rear unit (all surfaces behind the stop) |  | 55.77 | mm | 0.08 | printed | Embodiment 10 in text.md, f/f_R |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is given for a distant object. The space after surface 4 and the one after surface 11
  become 0.5 and 0.5 when the lens is focused at a magnification of -0.19871.
- Surface 19: the table prints 25.7740 without a minus sign. With -25.774 the focal length is
  28.4998 and the printed ratio f/f_R = 0.511 follows.
- The table was read by an AI from the text of the patent and traced before it was taken.
