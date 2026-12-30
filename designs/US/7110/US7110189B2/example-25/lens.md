# Camera lens, 3 elements, 26 mm, f/4.03

- lens: US7110189B2/example-25
- source: US7110189B2
- example: Table 25, photographing lens 250 in text.md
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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.453 | 2.7 | 1.492 / 57.5 | element 1, asphere |
| 2 | 9.562 | 1.06 | air |  |
| 3 | infinity | 2.86 | air | stop |
| 4 | 37.196 | 3.29 | 1.492 / 57.5 | element 2 |
| 5 | -9.148 | 6.15 | air | asphere |
| 6 | -8.941 | 1.7 | 1.492 / 57.5 | element 3 |
| 7 | -174.008 | 10.88228 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.25701 | -2.0876E-04 | 1.9679E-06 | -4.3745E-07 | 6.0558E-09 |
| 5 | 0.42839 | 1.407E-04 | -3.038E-06 | 1.4782E-07 | -1.3592E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Table 25, photographing lens 250 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of coefficients calls the first aspheric surface "2nd surface"; the lens table marks
  surface 1 as aspheric, as in most of the other lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
