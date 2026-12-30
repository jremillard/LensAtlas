# Camera lens, 6 elements, 7.95 mm, f/2.8

- lens: US6285516B1/embodiment-4
- source: US6285516B1
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.95
- f_number: 2.8
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Photographic lens for electronic
still camera". It has 6 elements and 4 aspheric surfaces. The focal length is 7.95 mm at f/2.8, with
a half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.8988 | 0.5 | 1.64769 / 33.8 | element 1, asphere |
| 2 | 4.0657 | 0.43298 | air | asphere |
| 3 | 6.5519 | 1.86619 | 1.83481 / 42.7 | element 2 |
| 4 | -4.9689 | 0.61101 | air |  |
| 5 | infinity | 2.25385 | air | stop |
| 6 | -6.3929 | 1.3107 | 1.8061 / 40.7 | element 3, asphere |
| 7 | -3.8413 | 0.47143 | air | asphere |
| 8 | -4.3369 | 0.5 | 1.84666 / 23.8 | element 4 |
| 9 | 12.9974 | 0.29051 | air |  |
| 10 | 28.3278 | 2.88018 | 1.83481 / 42.7 | element 5 |
| 11 | -5.4467 | 4.86058 | air |  |
| 12 | infinity | 1.78 | 1.5168 / 64.2 | element 6 |
| 13 | infinity | -0.04371888 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.0031219 | -3.724259E-03 | 2.043428E-04 | -7.026712E-05 | 4.129832E-06 |
| 2 | -0.5079924 | -1.764746E-04 | 6.009977E-04 | -1.891236E-04 | 1.52388E-05 |
| 6 | -1.1099498 | 2.851851E-03 | 8.697337E-04 | -1.391654E-04 | 4.380509E-06 |
| 7 | -0.6719766 | 3.272193E-03 | 2.910208E-04 | 2.826309E-05 | -6.524601E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.95 | mm | 0.0318 | printed | Embodiment 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
