# Camera lens, 4 elements, 35 mm, f/3.6

- lens: US5546236A/embodiment-5
- source: US5546236A
- example: Embodiment 5 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 3.6
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle photographic lens system". It
has 4 elements and 3 aspheric surfaces. The focal length is 35 mm at f/3.6, with a half field of
31.5 degrees.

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
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.108 | 5.3 | 1.7725 / 49.66 | element 1 |
| 2 | 13.538 | 1.7 | air |  |
| 3 | -23.985 | 1 | 1.76182 / 26.52 | element 2 |
| 4 | 12.574 | 0.5 | air | asphere |
| 5 | 13.053 | 2.6 | 1.834 / 37.16 | element 3 |
| 6 | -18.981 | 1 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | -13.342 | 1 | 1.49241 / 57.66 | element 4, asphere |
| 9 | -15.814 | 26.1 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 9.2446E-05 | 3.7307E-06 | -7.5406E-08 | 4.7145E-10 |
| 8 | -0.0125 | 6.9862E-04 | -1.2745E-07 | 8.4542E-07 | -1.9435E-08 |
| 9 | 0.3297 | 6.7651E-04 | -2.254E-06 | 8.0052E-07 | -1.1065E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 26.1 | mm | 0.21 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints P = 1 + K.
- The table was read by an AI from the text of the patent and traced before it was taken.
