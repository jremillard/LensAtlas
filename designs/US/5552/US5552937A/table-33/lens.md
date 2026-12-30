# Wide-angle zoom lens for a video camera, 7 elements, 3 to 8.58 mm, f/2.079 to 3.176

- lens: US5552937A/table-33
- source: US5552937A
- example: Table 33 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3.008 to 8.581
- f_number: 2.079 to 3.176
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Wide-angel aspheric zoom
lens". It has 7 elements and 3 aspheric surfaces. The focal length is 3.008 to 8.581 mm at f/2.079
to 3.176. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d6 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 3.008 | 2000 | 2.079 | 14.195 | 1.6 | 1.790095 |
| 2 | 6.874 | 2000 | 2.834 | 4.102 | 6.028 | 1.760849 |
| 3 | 8.581 | 2000 | 3.176 | 2.539 | 8.016 | 1.718889 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.25 | 1.2 | 1.66793 / 55.3 | element 1, asphere |
| 2 | 5.7 | 1.47 | air |  |
| 3 | 16.306 | 0.8 | 1.7725 / 49.6 | element 2 |
| 4 | 4.887 | 1.33 | air |  |
| 5 | 6.574 | 1.7 | 1.80518 / 25.5 | element 3 |
| 6 | 12.616 | d6 | air |  |
| 7 | infinity | 1 | air |  |
| 8 | 6.152 | 2.4 | 1.60602 / 57.4 | element 4, asphere |
| 9 | -15.124 | 0.1 | air | asphere |
| 10 | 10.896 | 2 | 1.58913 / 61.2 | element 5 |
| 11 | -10.896 | 0.82 | 1.68649 / 30.9 | element 6 |
| 12 | 4.3 | 0.45 | air |  |
| 13 | 11.234 | 1.6 | 1.51823 / 59 | element 7 |
| 14 | -11.234 | d14 | air |  |
| 15 | infinity | 4.5 | 1.51633 / 64.1 | plate |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.888E-04 | -4.405E-06 | 1.68E-07 | -1.86E-09 |
| 8 | 0 | -8.333E-04 | 3.249E-05 | -8.47E-06 | 2.786E-07 |
| 9 | 0 | 8.804E-06 | 4.337E-05 | -1.022E-05 | 4.034E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.008 | mm | 0.012 | printed | Table 33 in text.md |
| f_2 | focal length | position 2 | 6.874 | mm | 0.0275 | printed | Table 33 in text.md |
| f_3 | focal length | position 3 | 8.581 | mm | 0.0343 | printed | Table 33 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives a half field of about 40 degrees at the shortest focal length; the tables print no
  field.
- The patent gives the zoom distances for an object at 2 m; so the object is put there. The printed
  focal lengths are those for a distant object. The image moves by 0.07 mm over the zoom range, more
  than in the other examples; a small misprint is possible.
- Surface 7 is a place without glass 1 mm in front of the second group, probably the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
