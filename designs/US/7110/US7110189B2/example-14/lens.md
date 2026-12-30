# Camera lens, 3 elements, 26 mm, f/4.03

- lens: US7110189B2/example-14
- source: US7110189B2
- example: Table 14, photographing lens 140 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26
- f_number: 4.03
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Film Co., Ltd. from the patent "Photographing lens having three lens
element". It has 3 elements and 2 aspheric surfaces. The focal length is 26 mm at f/4.03, with a
half field of 40.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.492 | 2.7 | 1.492 / 57.5 | element 1, asphere |
| 2 | 10.25 | 1.86 | air |  |
| 3 | infinity | 3.19 | air | stop |
| 4 | 122.923 | 2.91 | 1.72 / 50.3 | element 2 |
| 5 | -14.522 | 4.84 | air |  |
| 6 | -10.861 | 1.6 | 1.492 / 57.5 | element 3, asphere |
| 7 | -93.217 | 12.08 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.46259 | -7.41791E-05 | 2.94197E-06 | -1.99691E-07 | 3.10913E-10 |
| 6 | -4.22607 | -5.52313E-04 | 6.67069E-06 | -8.19458E-08 | 4.70424E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Table 14, photographing lens 140 in text.md |
| bf | paraxial focus from the last surface |  | 12.08 | mm | 0.5 | printed | Table 14, photographing lens 140 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
