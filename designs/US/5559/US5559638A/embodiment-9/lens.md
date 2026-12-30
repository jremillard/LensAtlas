# Camera lens, 10 elements, 28.5 mm, f/2.04

- lens: US5559638A/embodiment-9
- source: US5559638A
- example: Embodiment 9 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.5
- f_number: 2.04
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system #6". It has 10
elements with spherical surfaces only. The focal length is 28.5 mm at f/2.04, with a half field of
37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.8139 | 2.26 | 1.804 / 46.57 | element 1 |
| 2 | 20.0633 | 7.3167 | air |  |
| 3 | 191.801 | 3.88 | 1.84666 / 23.78 | element 2 |
| 4 | -102.8595 | 1.8 | air |  |
| 5 | 30.8677 | 1.9 | 1.60311 / 60.7 | element 3 |
| 6 | 19.1292 | 7 | air |  |
| 7 | -30.5972 | 1.8 | 1.64769 / 33.8 | element 4 |
| 8 | 351.2147 | 0.15 | air |  |
| 9 | 44.409 | 6.6 | 1.804 / 46.57 | element 5 |
| 10 | -25.704 | 2 | 1.80518 / 25.43 | element 6 |
| 11 | -35.0436 | 2.5001 | air |  |
| 12 | 35.3282 | 2.8 | 1.7725 / 49.66 | element 7 |
| 13 | 46.8352 | 7.6962 | air |  |
| 14 | infinity | 7.1527 | air | stop |
| 15 | -20.0505 | 1.5 | 1.84666 / 23.78 | element 8 |
| 16 | -101.8755 | 3.6009 | 1.83481 / 42.72 | element 9 |
| 17 | -35.8818 | 0.15 | air |  |
| 18 | -252.2896 | 5.6934 | gradient 1 | element 10 |
| 19 | -28.1141 | 37.1998 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.60311 |
| 1 | 0.5876 | N01 | 0.054155 |
| 1 | 0.5876 | N02 | -0.0004651 |
| 1 | 0.6563 | N00 | 1.60008 |
| 1 | 0.6563 | N01 | 0.05386 |
| 1 | 0.6563 | N02 | -0.00046256 |
| 1 | 0.4861 | N00 | 1.61002 |
| 1 | 0.4861 | N01 | 0.054844 |
| 1 | 0.4861 | N02 | -0.00047102 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.5 | mm | 0.02 | printed | Embodiment 9 in text.md |
| f_rear | focal length of the rear unit (all surfaces behind the stop) |  | 53.07 | mm | 0.08 | printed | Embodiment 9 in text.md, f/f_R |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is given for a distant object. The space after surface 4 and the one after surface 11
  become 0.5 and 0.5 when the lens is focused at a magnification of -0.19871.
- The table was read by an AI from the text of the patent and traced before it was taken.
