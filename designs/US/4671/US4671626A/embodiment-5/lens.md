# Camera lens, 5 elements, 100 mm, f/1.73

- lens: US4671626A/embodiment-5
- source: US4671626A
- example: Embodiment 5 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.73
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Photographic lens system". It has
5 elements and 1 aspheric surface. The focal length is 100 mm at f/1.73, with a half field of 23
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.755 | 10 | 1.713 / 53.93 | element 1 |
| 2 | 133.457 | 0.45 | air |  |
| 3 | 47.839 | 7.42 | 1.5916 / 30.9 | element 2 |
| 4 | 27.921 | 27.46 | air | asphere |
| 5 | -29.913 | 3.35 | 1.75 / 25.14 | element 3 |
| 6 | -502.506 | 2.6 | air |  |
| 7 | -108.123 | 5.93 | 1.834 / 37.05 | element 4 |
| 8 | -44.863 | 0.45 | air |  |
| 9 | 804.443 | 8 | 1.7885 / 45.68 | element 5 |
| 10 | -56.044 | 72.81764 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 7.5304156E-07 | 1.29511E-09 | -1.6784684E-12 | 6.2728043E-15 | 2.1127977E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
