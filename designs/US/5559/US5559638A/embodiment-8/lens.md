# Camera lens, 10 elements, 28.5 mm, f/2.04

- lens: US5559638A/embodiment-8
- source: US5559638A
- example: Embodiment 8 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.5
- f_number: 2.04
- half_field_deg: 37.63
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system #6". It has 10
elements with spherical surfaces only. The focal length is 28.5 mm at f/2.04, with a half field of
37.63 degrees.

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
- Half field: 37.63 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.0445 | 2.26 | 1.804 / 46.57 | element 1 |
| 2 | 23.043 | 7.5611 | air |  |
| 3 | 215.6589 | 3.88 | 1.84666 / 23.78 | element 2 |
| 4 | -112.9342 | 1.8407 | air |  |
| 5 | 39.1031 | 1.9 | 1.60311 / 60.7 | element 3 |
| 6 | 22.0958 | 6.2 | air |  |
| 7 | -33.3715 | 1.8 | 1.64769 / 33.8 | element 4 |
| 8 | 489.0748 | 0.15 | air |  |
| 9 | 48.778 | 7.1543 | 1.804 / 46.57 | element 5 |
| 10 | -31.1237 | 2 | 1.80518 / 25.43 | element 6 |
| 11 | -42.1786 | 2.7976 | air |  |
| 12 | 31.1788 | 2.8 | 1.7725 / 49.66 | element 7 |
| 13 | 48.5705 | 7.6391 | air |  |
| 14 | infinity | 7.0844 | air | stop |
| 15 | -21.9637 | 1.5 | 1.80518 / 25.43 | element 8 |
| 16 | 178.9699 | 2.1 | 1.6516 | front part, constant index of element 9 |
| 17 | infinity | 1.4511 | gradient 1 | plane inside the lens where the gradient begins |
| 18 | -49.8028 | 0.15 | air |  |
| 19 | -105.9556 | 5.5314 | 1.83481 / 42.72 | element 10 |
| 20 | -23.67 | 37.2001 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.6516 |
| 1 | 0.5876 | N01 | 0.28285 |
| 1 | 0.6563 | N00 | 1.64821 |
| 1 | 0.6563 | N01 | 0.28115 |
| 1 | 0.4861 | N00 | 1.65934 |
| 1 | 0.4861 | N01 | 0.28681 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.5 | mm | 0.02 | printed | Embodiment 8 in text.md |
| f_rear | focal length of the rear unit (all surfaces behind the stop) |  | 52.97 | mm | 0.08 | printed | Embodiment 8 in text.md, f/f_R |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is given for a distant object. The space after surface 4 and the one after surface 11
  become 0.5 and 0.5 when the lens is focused at a magnification of -0.19871.
- Gradient glass: the text says that the front part of this lens has the constant index N_0 and that
  the gradient begins at a plane 2 mm behind its front face. The plane is a surface of its own here,
  so the numbers of the surfaces behind it are one higher than in the patent. With 2.1 mm the focal
  length is 28.500 and f/f_R is 0.538 as printed; with 2.0 mm the focal length is 28.00. So 2 is a
  rounded number.
- The table was read by an AI from the text of the patent and traced before it was taken.
