# Camera lens, 2 elements, 7.408 mm, f/2.1

- lens: US5812327A/embodiment-2
- source: US5812327A
- example: Table 2 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.408
- f_number: 2.1
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Hinode Co., Ltd. from the patent "Imaging lens". It has 2 elements and 4 aspheric
surfaces. The focal length is 7.408 mm at f/2.1.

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
- Field: image heights up to 2.25.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.754 | 3.6523 | 1.491 / 57.8 | element 1, asphere |
| 2 | 3.786 | 1.1972 | air | asphere |
| 3 | infinity | 1 | air | stop |
| 4 | 3.396 | 2.157 | 1.491 / 57.8 | element 2, asphere |
| 5 | -10.265 | 5.035201 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -3.1929 | -3.9407E-04 | -1.4333E-04 | 5.0607E-06 | -3.0841E-07 |
| 2 | -5.107 | -1.7361E-03 | -5.7085E-04 | 2.3311E-05 | 2.2019E-07 |
| 4 | -0.31098 | -6.1367E-03 | -1.4512E-04 | 1.2263E-04 | -3.7188E-05 |
| 5 | 6.6661 | 2.3442E-03 | 4.882E-04 | -3.1412E-04 | 1.674E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.408 | mm | 0.0296 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is not printed as an angle. The plots go to 2.25 mm beside the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
