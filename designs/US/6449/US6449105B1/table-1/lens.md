# Camera lens, 2 elements, 3.893 mm, f/2.2

- lens: US6449105B1/table-1
- source: US6449105B1
- example: Table 1 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.893
- f_number: 2.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Milestone Co., Ltd. from the patent "Image pickup lens system". It has 2 elements
and 4 aspheric surfaces. The focal length is 3.893 mm at f/2.2.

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
| 1 | 3.13 | 1.5 | 1.583 / 30 | element 1, asphere |
| 2 | 1.41 | 0.8 | air | asphere |
| 3 | infinity | 0.2 | air | front face of the stop |
| 4 | infinity | 0.4 | air | stop |
| 5 | -76.84 | 1.8 | 1.491 / 57.8 | element 2, asphere |
| 6 | -1.45 | 0.4 | air | asphere |
| 7 | infinity | 2 | air | rear stop |
| 8 | infinity | 0.95 | 1.52 | plate |
| 9 | infinity | 1.777781 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.15 | 8.595E-03 | -7.889E-04 | 3.349E-04 | -2.114E-05 |
| 2 | 0.7534 | 2.955E-02 | 8.024E-02 | -1.174E-01 | 9.262E-02 |
| 5 | 2873 | -3.217E-02 | 2.247E-03 | 8.691E-03 | -1.068E-02 |
| 6 | -0.3463 | 2.609E-03 | 6.617E-03 | -2.343E-03 | 2.555E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.893 | mm | 0.0156 | printed | Table 1 in text.md |
| element_1 | focal length of element 1 |  | -6.48 | mm | 0.0259 | printed | text.md |
| element_2 | focal length of element 2 |  | 2.99 | mm | 0.012 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is a sheet 0.2 mm thick; surfaces 3 and 4 are its two faces. The table has a second stop
  behind the lenses (surface 7).
- The patent prints no image distance. The cover glass is part of the table; it has no Abbe number
  there.
- The table was read by an AI from the text of the patent and traced before it was taken.
