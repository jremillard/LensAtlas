# Camera lens, 5 elements, 24.3 mm, f/4.62

- lens: US5398136A/embodiment-5
- source: US5398136A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.3
- f_number: 4.62
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., Ltd. from the patent "Photographic lens system". It has 5 elements and
one aspheric surface. The focal length is 24.3 mm at f/4.62.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.897 | 0.9 | 1.67339 / 29.25 | element 1 |
| 2 | 22.902 | 0.3 | air |  |
| 3 | 9.018 | 2.4 | 1.8042 / 46.5 | element 2 |
| 4 | -31.542 | 0.5 | air |  |
| 5 | 21.724 | 1.6 | 1.84666 / 23.62 | element 3 |
| 6 | 23.711 | 1.4 | air | asphere |
| 7 | infinity | 2.2 | air | stop |
| 8 | -7.931 | 1.5 | 1.801 / 46.54 | element 4 |
| 9 | -6.908 | 4 | air |  |
| 10 | -6.1 | 1.2 | 1.67339 / 29.25 | element 5 |
| 11 | -9.977 | 12.405065 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 14.017 | 1.8997E-04 | 5.9954E-05 | -3.2146E-06 | 1.7821E-08 | 2.9365E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.3 | mm | 0.0972 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
