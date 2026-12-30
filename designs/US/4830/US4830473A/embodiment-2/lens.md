# Telephoto lens with rear converter, 7 elements, 68 mm, f/5

- lens: US4830473A/embodiment-2
- source: US4830473A
- example: Embodiment 2 (Table 4) in text.md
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
| 1 | 11.965 | 4.5 | 1.6968 / 56.47 | element 1 |
| 2 | 24.785 | 1.8 | air |  |
| 3 | -35.651 | 1.2 | 1.64769 / 33.88 | element 2 |
| 4 | 11.098 | 1.1 | air |  |
| 5 | 19.423 | 4 | 1.7725 / 49.77 | element 3 |
| 6 | -19.423 | 0.15 | air |  |
| 7 | -28.159 | 1.3 | 1.4914 / 57.82 | element 4, asphere |
| 8 | -91.526 | 1.3 | air |  |
| 9 | infinity | 1.8 | air | stop |
| 10 | -307.651 | 1.9 | 1.584 / 31 | element 5, asphere |
| 11 | -14.814 | 0.9 | air |  |
| 12 | -12.35 | 2.364 | 1.6165 / 30.98 | element 6 |
| 13 | -7.359 | 1.069 | 1.878 / 38.14 | element 7 |
| 14 | -42.821 | 37.33632 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -1.2491E-05 | -4.2177E-08 | 1.1229E-08 | 4.4337E-13 | -8.5153E-17 |
| 10 | 0 | 9.7577E-05 | 1.0788E-06 | 9.246E-09 | 3.3309E-12 | 4.3939E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 68 | mm | 0.272 | printed | Embodiment 2 (Table 4) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance is not printed.
- The aspheric terms have the powers 2 to 12; the first is zero.
- The rear converter (surfaces 10 to 14) stands behind the 35 mm camera lens. The patent also prints
  how far its aspheric surface departs from the sphere at several heights; the terms give the same
  values.
- The heading of table 4 says Embodiment 1; it is embodiment 2.
- The table was read by an AI from the text of the patent and traced before it was taken.
