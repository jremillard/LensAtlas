# Camera lens, 3 elements, 100 mm, f/3.5

- lens: US4787724A/embodiment-13
- source: US4787724A
- example: Embodiment 13 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Triplet type objective with a
diaphragm arranged behind the lens system". It has 3 elements and 2 aspheric surfaces. The focal
length is 100 mm at f/3.5, with a half field of 30 degrees.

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
- Half field: 30 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.025 | 10.19 | 1.7885 / 45.68 | element 1 |
| 2 | 96.343 | 2.76 | air |  |
| 3 | -125.127 | 3.15 | 1.584 / 31 | element 2, asphere |
| 4 | 27.024 | 8.36 | air |  |
| 5 | 67.093 | 5.01 | 1.4914 / 57.8 | element 3, asphere |
| 6 | -54.605 | 5.26 | air |  |
| 7 | infinity | 74.80523 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 8.2271E-07 | 1.8044E-11 | 7.4521E-17 | 1.7643E-20 | 1.1194E-24 |
| 5 | 0 | -4.4095E-07 | -2.9946E-12 | -8.4125E-15 | -2.0598E-15 | -1.6315E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no image distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
