# Camera lens, 3 elements, 7.5 mm, f/3.5

- lens: US7110189B2/example-6
- source: US7110189B2
- example: Table 6, photographing lens 60 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.5
- f_number: 3.5
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Film Co., Ltd. from the patent "Photographing lens having three lens
element". It has 3 elements and 2 aspheric surfaces. The focal length is 7.5 mm at f/3.5, with a
half field of 35 degrees.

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
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.255 | 1.25 | 1.492 / 57.5 | element 1 |
| 2 | 5.937 | 0.44 | air | asphere |
| 3 | infinity | 0.32 | air | stop |
| 4 | -34.067 | 1.59 | 1.772 / 49.6 | element 2 |
| 5 | -2.53 | 0.36 | air |  |
| 6 | -3.357 | 1 | 1.585 / 29.9 | element 3, asphere |
| 7 | infinity | 0.3 | air |  |
| 8 | infinity | 1 | 1.5168 / 64.2 | plate |
| 9 | infinity | 4.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.20187E-02 | -4.54356E-03 | 1.56946E-02 | -5.29393E-03 |
| 6 | 2.197792 | -1.03414E-02 | 1.6113E-02 | -6.81249E-03 | 1.29696E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.5 | mm | 0.03 | printed | Table 6, photographing lens 60 in text.md |
| bf | paraxial focus from the last surface |  | 4.51 | mm | 0.5 | printed | Table 6, photographing lens 60 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
