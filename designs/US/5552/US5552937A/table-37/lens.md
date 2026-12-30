# Wide-angle zoom lens for a video camera, 7 elements, 3 to 8.56 mm, f/2.088 to 3.203

- lens: US5552937A/table-37
- source: US5552937A
- example: Table 37 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3 to 8.559
- f_number: 2.088 to 3.203
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Wide-angel aspheric zoom
lens". It has 7 elements and 3 aspheric surfaces. The focal length is 3 to 8.559 mm at f/2.088 to
3.203. The table gives 3 positions.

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
| 1 | 3 | 2000 | 2.088 | 14.195 | 1.6 | 1.812257 |
| 2 | 6.855 | 2000 | 2.854 | 4.104 | 6.009 | 1.82791 |
| 3 | 8.559 | 2000 | 3.203 | 2.54 | 7.962 | 1.836764 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.839 | 2 | 1.66793 / 55.3 | element 1, asphere |
| 2 | 5.942 | 1.17 | air |  |
| 3 | 12.779 | 0.8 | 1.7725 / 49.6 | element 2 |
| 4 | 4.737 | 1.64 | air |  |
| 5 | 6.594 | 1.7 | 1.80518 / 25.5 | element 3 |
| 6 | 11.293 | d6 | air |  |
| 7 | infinity | 1 | air |  |
| 8 | 6.434 | 2.4 | 1.60602 / 57.4 | element 4, asphere |
| 9 | -13.616 | 0.1 | air | asphere |
| 10 | 10.374 | 2 | 1.58913 / 61.2 | element 5 |
| 11 | -10.374 | 0.82 | 1.68649 / 30.9 | element 6 |
| 12 | 4.294 | 0.46 | air |  |
| 13 | 11.783 | 1.6 | 1.51823 / 59 | element 7 |
| 14 | -11.783 | d14 | air |  |
| 15 | infinity | 4.5 | 1.51633 / 64.1 | plate |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.587E-04 | -4.139E-06 | 1.63E-07 | -2.37E-09 |
| 8 | 0 | -9.56E-04 | 1.731E-05 | -7.426E-06 | 1.227E-07 |
| 9 | 0 | -1.744E-04 | 2.388E-05 | -8.925E-06 | 2.705E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3 | mm | 0.012 | printed | Table 37 in text.md |
| f_2 | focal length | position 2 | 6.855 | mm | 0.0274 | printed | Table 37 in text.md |
| f_3 | focal length | position 3 | 8.559 | mm | 0.0342 | printed | Table 37 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives a half field of about 40 degrees at the shortest focal length; the tables print no
  field.
- The patent gives the zoom distances for an object at 2 m; so the object is put there. The printed
  focal lengths are those for a distant object. The image then stays at the same place, which proves
  the table.
- Surface 7 is a place without glass 1 mm in front of the second group, probably the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
