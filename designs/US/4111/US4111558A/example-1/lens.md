# Camera lens, 9 elements, 5.5 mm, f/1.6

- lens: US4111558A/example-1
- source: US4111558A
- example: Example I in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.5
- f_number: 1.6
- half_field_deg: 50.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Retrofocus type wide angle objective lens".
It has 9 elements and 1 aspheric surface. The focal length is 5.5 mm at f/1.6, with a half field of
50.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.52 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.7136 | 2 | 1.72 / 50.2 | element 1, asphere |
| 2 | 15.1664 | 8.48 | air |  |
| 3 | 870.701 | 2.94 | 1.80518 / 25.4 | element 2 |
| 4 | -65.178 | 0.15 | air |  |
| 5 | 20.854 | 0.81 | 1.72 / 50.2 | element 3 |
| 6 | 8.4041 | 5 | air |  |
| 7 | 52.795 | 18.93 | 1.80518 / 25.4 | element 4 |
| 8 | -18.746 | 0.61 | air |  |
| 9 | -10.4516 | 1 | 1.62041 / 60.3 | element 5 |
| 10 | -15.051 | 1.04 | air |  |
| 11 | -158.269 | 5.62 | 1.7725 / 49.7 | element 6 |
| 12 | -16.2677 | 2.2 | 1.84666 / 23.9 | element 7 |
| 13 | 16.3345 | 0.71 | air |  |
| 14 | 24.348 | 3.88 | 1.64 / 60.2 | element 8 |
| 15 | -13.039 | 0.15 | air |  |
| 16 | 19.202 | 2.15 | 1.6516 / 58.6 | element 9 |
| 17 | -66.419 | 14.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.0846E-05 | -4.9415E-08 | 4.0783E-11 | 1.6506E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.5 | mm | 0.022 | printed | Example I in text.md |
| bf | paraxial focus from the last surface |  | 14.8 | mm | 0.033 | printed | Example I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Asphere on surface 1: the formula is missing in the text (it was a picture). The terms A, B, C, D,
  E are taken as the factors of y², y⁴, y⁶, y⁸, y¹⁰, as in other patents of Canon; A is 0.
- Stop: the diaphragm lies between the second and the third group; its exact place is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
