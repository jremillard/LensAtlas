# Telephoto lens with rear converter, 7 elements, 68 mm, f/5

- lens: US4830473A/embodiment-5
- source: US4830473A
- example: Embodiment 5 (Table 7) in text.md
- type: telephoto lens with rear converter
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 68
- f_number: 5
- half_field_deg: 17.65
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens with rear converter by Minolta Camera Kabushiki Kaisha from the patent "Rear
conversion lens system". It has 7 elements and 2 aspheric surfaces. The focal length is 68 mm at
f/5, with a half field of 17.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.266 | 4.6 | 1.6968 / 56.47 | element 1 |
| 2 | 27.112 | 1.65 | air |  |
| 3 | -38.243 | 1.2 | 1.6398 / 34.55 | element 2 |
| 4 | 11.108 | 1.26 | air |  |
| 5 | 20.546 | 3.7 | 1.7545 / 51.57 | element 3 |
| 6 | -20.516 | 0.15 | air |  |
| 7 | -37.813 | 1.5 | 1.4914 / 57.82 | element 4, asphere |
| 8 | -500 | 1.3 | air |  |
| 9 | infinity | 1.9 | air | stop |
| 10 | 116.596 | 2.2 | 1.584 / 31 | element 5, asphere |
| 11 | -16.114 | 1.1 | air |  |
| 12 | -11.734 | 1.092 | 1.85 / 40.04 | element 6 |
| 13 | 42.619 | 2.367 | 1.57309 / 42.59 | element 7 |
| 14 | -43.438 | 37.70062 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -7.4385E-06 | 2.071E-07 | 6.9128E-09 | 4.066E-13 | 1.5528E-17 |
| 10 | 0 | 6.42728E-05 | -5.4802E-09 | 2.8141E-08 | -6.2427E-13 | -2.233E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 68 | mm | 0.272 | printed | Embodiment 5 (Table 7) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance is not printed.
- The aspheric terms have the powers 2 to 12; the first is zero.
- The rear converter (surfaces 10 to 14) stands behind the 38 mm camera lens. The patent also prints
  how far its aspheric surface departs from the sphere at several heights; the terms give the same
  values.
- The table was read by an AI from the text of the patent and traced before it was taken.
