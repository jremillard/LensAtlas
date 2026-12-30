# Camera lens, 3 elements, 100 mm, f/2.8

- lens: US4787724A/embodiment-11
- source: US4787724A
- example: Embodiment 11 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Triplet type objective with a
diaphragm arranged behind the lens system". It has 3 elements and 2 aspheric surfaces. The focal
length is 100 mm at f/2.8, with a half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- All lengths are given for a focal length of 100.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.824 | 10 | 1.7885 / 45.68 | element 1 |
| 2 | 91.542 | 2.57 | air |  |
| 3 | -202.258 | 3.42 | 1.584 / 31 | element 2 |
| 4 | 26.758 | 7.95 | air | asphere |
| 5 | 73.592 | 7.14 | 1.4914 / 57.8 | element 3 |
| 6 | -57.027 | 4.29 | air | asphere |
| 7 | infinity | 74.30283 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 1.0452E-06 | -1.3199E-10 | -2.97E-15 | -2.0207E-18 | -1.008E-21 |
| 6 | 0 | -6.1739E-07 | -4.2239E-10 | -1.5244E-12 | -1.32E-14 | 1.0401E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no image distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
