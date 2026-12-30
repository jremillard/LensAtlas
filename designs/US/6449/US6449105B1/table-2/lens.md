# Camera lens, 2 elements, 2.879 mm, f/2.3

- lens: US6449105B1/table-2
- source: US6449105B1
- example: Table 2 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.879
- f_number: 2.3
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Milestone Co., Ltd. from the patent "Image pickup lens system". It has 2 elements
and 4 aspheric surfaces. The focal length is 2.879 mm at f/2.3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.6 | 0.8 | 1.491 / 57.8 | element 1, asphere |
| 2 | 1.09 | 0.72 | air | asphere |
| 3 | infinity | 0.2 | air | front face of the stop |
| 4 | infinity | 0.44 | air | stop |
| 5 | -34.7 | 0.99 | 1.491 / 57.8 | element 2, asphere |
| 6 | -1.14 | 0.16 | air | asphere |
| 7 | infinity | 2 | air | rear stop |
| 8 | infinity | 1.2 | 1.52 | plate |
| 9 | infinity | 0.9288735 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.914 | 5.612E-02 | -4.885E-03 | -8.339E-04 | 4.14E-03 |
| 2 | 1.053 | 1.48E-01 | 3.708E-02 | -1.625E-01 | 4.518E-01 |
| 5 | 1082 | -1.334E-02 | -1.1E-02 | -3.116E-02 | 4.231E-02 |
| 6 | -0.5559 | -7.34E-03 | 1.64E-02 | -2.368E-02 | 5.129E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.879 | mm | 0.0115 | printed | Table 2 in text.md |
| element_1 | focal length of element 1 |  | -4.63 | mm | 0.0185 | printed | text.md |
| element_2 | focal length of element 2 |  | 2.38 | mm | 0.00952 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is a sheet 0.2 mm thick; surfaces 3 and 4 are its two faces. The table has a second stop
  behind the lenses (surface 7).
- The patent prints no image distance. The cover glass is part of the table; it has no Abbe number
  there.
- The asphere of surface 2 has one power of ten, e-1, printed for four terms. Used here: A6 =
  0.03708. Then the light is sharp to 0.007 mm at 11, 20 and 29 degrees; with 0.3708 the blur is 5
  to 8 times larger, and with the power at another term it is no better.
- The table was read by an AI from the text of the patent and traced before it was taken.
