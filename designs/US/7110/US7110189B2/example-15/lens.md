# Camera lens, 3 elements, 26 mm, f/4.03

- lens: US7110189B2/example-15
- source: US7110189B2
- example: Table 15, photographing lens 150 in text.md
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
| 1 | 8.439 | 2.7 | 1.62 / 60.3 | element 1, asphere |
| 2 | 8.883 | 1.66 | air |  |
| 3 | infinity | 3 | air | stop |
| 4 | 1271.043 | 2.75 | 1.772 / 49.6 | element 2 |
| 5 | -14.203 | 5.65 | air |  |
| 6 | -14.766 | 1.6 | 1.72 / 50.3 | element 3, asphere |
| 7 | -56.918 | 11.92 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.556999 | -2.78069E-05 | 2.61143E-06 | -1.75637E-07 | -1.93424E-10 |
| 6 | -8.58759 | -4.04354E-04 | 5.3839E-06 | -5.42049E-08 | 2.51891E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Table 15, photographing lens 150 in text.md |
| bf | paraxial focus from the last surface |  | 11.92 | mm | 0.5 | printed | Table 15, photographing lens 150 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 6 is printed -41.766. It is taken as -14.766 (two digits exchanged): then
  the focal lengths of the whole lens (26.03), of the third lens (-28.14) and of the second and
  third lens together (33.57) are the printed 26.00, -28.14 and 33.57; with -41.766 the lens has
  18.70.
- The table was read by an AI from the text of the patent and traced before it was taken.
