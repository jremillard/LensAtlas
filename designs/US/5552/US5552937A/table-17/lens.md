# Wide-angle zoom lens for a video camera, 7 elements, 3 to 8.67 mm, f/2.041 to 3.141

- lens: US5552937A/table-17
- source: US5552937A
- example: Table 17 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3 to 8.672
- f_number: 2.041 to 3.141
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Wide-angel aspheric zoom
lens". It has 7 elements and 2 aspheric surfaces. The focal length is 3 to 8.672 mm at f/2.041 to
3.141. The table gives 3 positions.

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
| 1 | 3 | 2000 | 2.041 | 13.07 | 1 | 0.8125876 |
| 2 | 7.528 | 2000 | 2.916 | 2.607 | 5.158 | 0.81931 |
| 3 | 8.672 | 2000 | 3.141 | 1.694 | 6.211 | 0.8208365 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.636 | 1 | 1.6779 / 55.5 | element 1, asphere |
| 2 | 5.779 | 2.24 | air |  |
| 3 | 14.549 | 0.8 | 1.6968 / 55.6 | element 2 |
| 4 | 4.557 | 1.98 | air |  |
| 5 | 5.791 | 2 | 1.7552 / 27.5 | element 3 |
| 6 | 7.453 | d6 | air |  |
| 7 | infinity | 1 | air |  |
| 8 | 5.508 | 2.1 | 1.56883 / 56 | element 4 |
| 9 | -33.958 | 0.1 | air |  |
| 10 | 5.738 | 2.5 | 1.60311 / 60.7 | element 5, asphere |
| 11 | -7.244 | 0.7 | 1.74 / 28.2 | element 6 |
| 12 | 3.581 | 0.38 | air |  |
| 13 | 8.806 | 1.4 | 1.68893 / 31.1 | element 7 |
| 14 | -24.167 | d14 | air |  |
| 15 | infinity | 4.5 | 1.51633 / 64.1 | plate |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.927E-04 | 3.203E-06 | -9.79E-08 | 2.362E-09 |
| 10 | 0 | -8.338E-04 | -4.188E-05 | -2.641E-06 | -1.39E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3 | mm | 0.012 | printed | Table 17 in text.md |
| f_2 | focal length | position 2 | 7.528 | mm | 0.0301 | printed | Table 17 in text.md |
| f_3 | focal length | position 3 | 8.672 | mm | 0.0347 | printed | Table 17 in text.md |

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
