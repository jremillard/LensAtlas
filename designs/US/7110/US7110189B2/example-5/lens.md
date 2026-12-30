# Camera lens, 3 elements, 26 mm, f/4

- lens: US7110189B2/example-5
- source: US7110189B2
- example: Table 5, photographing lens 50 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26
- f_number: 4
- half_field_deg: 40.4
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Film Co., Ltd. from the patent "Photographing lens having three lens
element". It has 3 elements and 2 aspheric surfaces. The focal length is 26 mm at f/4, with a half
field of 40.4 degrees.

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
- Half field: 40.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.539 | 1.93 | 1.492 / 57.5 | element 1, asphere |
| 2 | -52.593 | 3.48 | air |  |
| 3 | infinity | 5.12 | air | stop |
| 4 | -357.351 | 4.82 | 1.834 / 37.3 | element 2 |
| 5 | -11.081 | 2.92 | air |  |
| 6 | -7.307 | 1.6 | 1.585 / 29.9 | element 3, asphere |
| 7 | -43.452 | 13.56 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 12.435952 | -1.48834E-04 | 9.70987E-07 | -5.39405E-09 | 0 |
| 6 | -0.43938 | -1.2146E-04 | 2.87772E-06 | -5.9445E-08 | 4.70955E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Table 5, photographing lens 50 in text.md |
| bf | paraxial focus from the last surface |  | 13.56 | mm | 0.5 | printed | Table 5, photographing lens 50 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
