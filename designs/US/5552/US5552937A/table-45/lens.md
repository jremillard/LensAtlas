# Wide-angle zoom lens for a video camera, 7 elements, 3 to 8.66 mm, f/2.098 to 3.292

- lens: US5552937A/table-45
- source: US5552937A
- example: Table 45 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3.001 to 8.661
- f_number: 2.098 to 3.292
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Wide-angel aspheric zoom
lens". It has 7 elements and 2 aspheric surfaces. The focal length is 3.001 to 8.661 mm at f/2.098
to 3.292. The table gives 3 positions.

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
| 1 | 3.001 | 2000 | 2.098 | 13.07 | 1 | 0.7953339 |
| 2 | 7.474 | 2000 | 3.038 | 2.657 | 5.166 | 0.7968787 |
| 3 | 8.661 | 2000 | 3.292 | 1.699 | 6.276 | 0.7955251 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.655 | 1 | 1.6779 / 55.5 | element 1 |
| 2 | 5.618 | 1.22 | air |  |
| 3 | 11.188 | 1.5 | 1.7725 / 49.6 | element 2, asphere |
| 4 | 4.677 | 2.19 | air |  |
| 5 | 6.807 | 2 | 1.80518 / 25.5 | element 3 |
| 6 | 9.987 | d6 | air |  |
| 7 | infinity | 1 | air |  |
| 8 | 6.353 | 2.2 | 1.60311 / 60.7 | element 4, asphere |
| 9 | -15.875 | 0.1 | air |  |
| 10 | 5.869 | 2.4 | 1.58913 / 61.2 | element 5 |
| 11 | -14.81 | 0.7 | 1.74 / 28.2 | element 6 |
| 12 | 3.34 | 0.41 | air |  |
| 13 | 8 | 1.4 | 1.60342 / 38 | element 7 |
| 14 | -41.147 | d14 | air |  |
| 15 | infinity | 4.5 | 1.51633 / 64.1 | plate |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.898E-04 | 2.831E-05 | -1.301E-06 | 4.225E-08 |
| 8 | 0 | -6.662E-04 | 5.591E-06 | -2.716E-06 | 1.434E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.001 | mm | 0.012 | printed | Table 45 in text.md |
| f_2 | focal length | position 2 | 7.474 | mm | 0.0299 | printed | Table 45 in text.md |
| f_3 | focal length | position 3 | 8.661 | mm | 0.0346 | printed | Table 45 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives a half field of about 40 degrees at the shortest focal length; the tables print no
  field.
- The patent gives the zoom distances for an object at 2 m; so the object is put there. The printed
  focal lengths are those for a distant object. The image then stays at the same place, which proves
  the table.
- The radius of surface 12 is printed as 3.040. Used here: 3.340. With it all three focal lengths
  fit within 0.2 % and the image stays in place; with 3.040 they are 14 to 29 % off.
- Surface 7 is a place without glass 1 mm in front of the second group, probably the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
