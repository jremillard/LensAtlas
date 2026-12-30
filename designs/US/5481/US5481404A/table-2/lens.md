# Zoom lens with a converter lens near the diaphragm, 30 mm f/8

- lens: US5481404A/table-2
- source: US5481404A
- example: Table 2 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30
- f_number: 8
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Zoom lens having super wide angle". It has 9
elements and 2 aspheric surfaces. The focal length is 30 mm at f/8, with a half field of 37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.281 | 2.38 | 1.56732 / 42.84 | element 1 |
| 2 | 59.527 | 1.47 | air |  |
| 3 | -22.688 | 2.99 | 1.835 / 42.98 | element 2 |
| 4 | 10.85 | 9 | 1.63854 / 55.45 | element 3 |
| 5 | -27.173 | 0.1 | air |  |
| 6 | 31.164 | 3.83 | 1.48749 / 70.44 | element 4 |
| 7 | -21.004 | 1 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 77.291 | 3 | 1.497 / 81.6 | element 5 |
| 10 | -31.18 | 0.17 | air |  |
| 11 | -92.441 | 1.54 | 1.69493 / 29.7 | element 6, asphere |
| 12 | 69.761 | 7.33 | air | asphere |
| 13 | -35.612 | 2.85 | 1.58144 / 40.89 | element 7 |
| 14 | -15.663 | 2.7 | air |  |
| 15 | -14.677 | 1.5 | 1.7725 / 49.62 | element 8 |
| 16 | -88.065 | 3.31 | air |  |
| 17 | -13.779 | 1.5 | 1.48749 / 70.44 | element 9 |
| 18 | -35.118 | 4.517112 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -309.392 | 6.69003E-05 | -1.54947E-06 | -3.78515E-07 | 1.75584E-08 |
| 12 | 78.388 | 1.02329E-04 | -7.14835E-06 | 3.64454E-08 | 4.87204E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30 | mm | 0.12 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The zoom lens at its wide-angle position with the converter lens of paragraphs 31 to 33 set
  between the diaphragm (surface 8) and the second group.
- The table was read by an AI from the text of the patent and traced before it was taken.
