# Camera lens, 4 elements, 33.91 mm, f/2.89

- lens: US5862000A/embodiment-5
- source: US5862000A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.91
- f_number: 2.89
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 4
elements and one aspheric surface. The focal length is 33.91 mm at f/2.89, with a half field of 32
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.965 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.259 | 2.55 | 1.72916 / 54.68 | element 1 |
| 2 | 33.394 | 1.05 | air |  |
| 3 | -33.156 | 1.1 | 1.6727 / 32.1 | element 2 |
| 4 | 14.353 | 1.93 | air |  |
| 5 | 22.627 | 2.7 | 1.67003 / 47.25 | element 3 |
| 6 | -22.627 | 9.56 | air |  |
| 7 | -8.261 | 1.2 | 1.52542 / 55.78 | element 4 |
| 8 | -11.7468 | 15.692821 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 4.4178E-07 | -9.8358E-07 | -1.6111E-08 | -4.4144E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33.91 | mm | 0.136 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 15.6931 | mm | 0.0628 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
- Stop: the text puts the aperture stop between the second and the third lens element. As a second
  possibility it names the space between the third and the fourth.
