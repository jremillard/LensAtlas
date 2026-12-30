# Wide-angle zoom lens for a video camera, 7 elements, 3 to 8.68 mm, f/2.058 to 3.434

- lens: US5552937A/table-5
- source: US5552937A
- example: Table 5 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3.001 to 8.681
- f_number: 2.058 to 3.434
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Wide-angel aspheric zoom
lens". It has 7 elements and 3 aspheric surfaces. The focal length is 3.001 to 8.681 mm at f/2.058
to 3.434. The table gives 3 positions.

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
| 1 | 3.001 | 2000 | 2.058 | 12.275 | 0.6 | 3.318659 |
| 2 | 6.253 | 2000 | 2.714 | 3.781 | 4.67 | 3.325137 |
| 3 | 8.681 | 2000 | 3.434 | 1.589 | 7.715 | 3.331911 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.638 | 1 | 1.72 / 50.3 | element 1, asphere |
| 2 | 6.101 | 1.54 | air |  |
| 3 | 29.47 | 0.8 | 1.7725 / 49.6 | element 2 |
| 4 | 4.592 | 1.75 | air |  |
| 5 | 7.155 | 2 | 1.80518 / 25.5 | element 3 |
| 6 | 14.443 | d6 | air |  |
| 7 | infinity | 1 | air |  |
| 8 | 6.013 | 2.5 | 1.58904 / 53.2 | element 4, asphere |
| 9 | -13.033 | 0.1 | air | asphere |
| 10 | 16.018 | 2.2 | 1.58913 / 61.2 | element 5 |
| 11 | -16.33 | 0.6 | 1.7552 / 27.5 | element 6 |
| 12 | 4.478 | 0.28 | air |  |
| 13 | 7.231 | 1.8 | 1.54072 / 47.2 | element 7 |
| 14 | -10.888 | d14 | air |  |
| 15 | infinity | 4.5 | 1.51633 / 64.1 | plate |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.52E-04 | 5.763E-06 | -2.113E-07 | 4.373E-09 |
| 8 | 0 | -9.794E-04 | -1.668E-05 | -1.536E-06 | -2.046E-07 |
| 9 | 0 | -2.321E-05 | -2.013E-05 | -1.278E-06 | -1.492E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.001 | mm | 0.012 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 6.253 | mm | 0.025 | printed | Table 5 in text.md |
| f_3 | focal length | position 3 | 8.681 | mm | 0.0347 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives a half field of about 40 degrees at the shortest focal length; the tables print no
  field.
- The patent gives the zoom distances for an object at 2 m; so the object is put there. The printed
  focal lengths are those for a distant object. The image then stays at the same place, which proves
  the table.
- The first zoom value of d14 is printed as 1.000. Used here: 0.600. With it the image is at the
  same place at all three positions within 0.02 mm; with 1.000 it is off by 0.4 mm at the wide end
  only.
- Surface 7 is a place without glass 1 mm in front of the second group, probably the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
