# Camera lens, 3 elements, 26 mm, f/4.03

- lens: US7110189B2/example-13
- source: US7110189B2
- example: Table 13, photographing lens 130 in text.md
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
| 1 | 9.10546 | 2.7 | 1.492 / 57.5 | element 1, asphere |
| 2 | 11.93 | 2.11 | air |  |
| 3 | infinity | 3.69 | air | stop |
| 4 | 61.035 | 3.02 | 1.713 / 53.9 | element 2 |
| 5 | -19.184 | 4.69 | air |  |
| 6 | -13.298 | 1.6 | 1.492 / 57.5 | element 3, asphere |
| 7 | -85.88 | 12.09 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.3709 | -4.7846E-05 | 1.3299E-06 | -8.5525E-08 | -2.7702E-10 |
| 6 | -7.833239 | -5.6029E-04 | 6.7414E-06 | -7.3762E-08 | 3.6795E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Table 13, photographing lens 130 in text.md |
| bf | paraxial focus from the last surface |  | 12.09 | mm | 0.5 | printed | Table 13, photographing lens 130 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
