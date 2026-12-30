# Photographic lens, 5 elements, 4.56 mm, f/2.55

- lens: US6075658A/embodiment-4
- source: US6075658A
- example: Embodiment 4 in text.md
- type: photographic lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.56
- f_number: 2.55
- half_field_deg: 29.3
- wavelength_um: 0.5461
- reading: AI

## Description

A photographic lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens". It has 5
elements with spherical surfaces only. The focal length is 4.56 mm at f/2.55, with a half field of
29.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.445 | 0.7 | 1.57047 / 42.5 | element 1 |
| 2 | 3.5 | 0.5 | air |  |
| 3 | 11.136 | 2.1 | 1.83962 / 42.8 | element 2 |
| 4 | -5.375 | 1 | air |  |
| 5 | infinity | 1.7 | air | stop |
| 6 | -50 | 1.8 | 1.59142 / 61 | element 3 |
| 7 | -4.5 | 0.1 | air |  |
| 8 | 11.039 | 1 | 1.85504 / 23.6 | element 4 |
| 9 | 3.942 | 0.5 | air |  |
| 10 | 7.038 | 2.3 | 1.83962 / 42.8 | element 5 |
| 11 | -12.92 | 1.7 | air |  |
| 12 | infinity | 1.9 | 1.51825 / 63.8 | filter or cover plate |
| 13 | infinity | 0.004270921 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.56 | mm | 0.0182 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal length of 4.56 mm is 1 % longer than the calculated one, and the printed back
  focus from surface 11, 3.00 mm with the plate as air, is 0.04 mm longer. The printed ratio f3/f =
  1.83 is 1.807 by calculation. Perhaps one digit of the text is wrong; no single one was proven.
- The table was read by an AI from the text of the patent and traced before it was taken.
