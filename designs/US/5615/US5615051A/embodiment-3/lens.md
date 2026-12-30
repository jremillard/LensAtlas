# Camera lens, 3 elements, 100 mm, f/2.8

- lens: US5615051A/embodiment-3
- source: US5615051A
- example: Embodiment 3 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 31.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Bright triplet". It has 3 elements and 2
aspheric surfaces. The focal length is 100 mm at f/2.8, with a half field of 31.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.174 | 10.92 | 1.729 / 54.68 | element 1, asphere |
| 2 | 94.957 | 4.13 | air |  |
| 3 | -149.133 | 2.34 | 1.688 / 31.08 | element 2 |
| 4 | 28.43 | 3.72 | air |  |
| 5 | 90.539 | 9.24 | 1.835 / 42.72 | element 3 |
| 6 | -80.165 | 3.19 | air | asphere |
| 7 | infinity | 74.245 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -4.4774E-07 | 8.3567E-11 | -7.0375E-13 |
| 6 | 0 | -1.887E-06 | 1.435E-09 | -9.3183E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 3 in text.md |
| bf | paraxial focus from the last surface |  | 74.245 | mm | 0.5 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
