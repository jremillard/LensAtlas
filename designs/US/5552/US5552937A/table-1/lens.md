# Wide-angle zoom lens for a video camera, 7 elements, 3 to 8.67 mm, f/2.061 to 3.198

- lens: US5552937A/table-1
- source: US5552937A
- example: Table 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3 to 8.672
- f_number: 2.061 to 3.198
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Wide-angel aspheric zoom
lens". It has 7 elements and 2 aspheric surfaces. The focal length is 3 to 8.672 mm at f/2.061 to
3.198. The table gives 3 positions.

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
| 1 | 3 | 2000 | 2.061 | 13.072 | 1 | 0.7769805 |
| 2 | 7.481 | 2000 | 2.954 | 2.646 | 5.17 | 0.7775541 |
| 3 | 8.672 | 2000 | 3.198 | 1.688 | 6.281 | 0.7790154 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.224 | 1 | 1.6779 / 55.5 | element 1, asphere |
| 2 | 6.088 | 1.78 | air |  |
| 3 | 15.522 | 0.8 | 1.7725 / 49.6 | element 2 |
| 4 | 4.702 | 1.59 | air |  |
| 5 | 6.364 | 2 | 1.80518 / 25.5 | element 3 |
| 6 | 10.423 | d6 | air |  |
| 7 | infinity | 1 | air |  |
| 8 | 5.898 | 2.3 | 1.60311 / 60.7 | element 4, asphere |
| 9 | -15.228 | 0.1 | air |  |
| 10 | 6.82 | 2.4 | 1.58913 / 61.2 | element 5 |
| 11 | -6.813 | 0.7 | 1.71736 / 29.5 | element 6 |
| 12 | 3.521 | 0.41 | air |  |
| 13 | 9.259 | 1.4 | 1.64769 / 33.9 | element 7 |
| 14 | -23.627 | d14 | air |  |
| 15 | infinity | 4.5 | 1.51633 / 64.1 | plate |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.632E-04 | 1.277E-06 | -5.798E-08 | 1.685E-09 |
| 8 | 0 | -7.416E-04 | -3.294E-06 | -1.715E-06 | 7.732E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3 | mm | 0.012 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 7.481 | mm | 0.0299 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 8.672 | mm | 0.0347 | printed | Table 1 in text.md |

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
