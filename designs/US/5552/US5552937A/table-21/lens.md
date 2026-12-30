# Wide-angle zoom lens for a video camera, 7 elements, 3 to 8.7 mm, f/2.067 to 3.17

- lens: US5552937A/table-21
- source: US5552937A
- example: Table 21 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3 to 8.7
- f_number: 2.067 to 3.17
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Wide-angel aspheric zoom
lens". It has 7 elements and 3 aspheric surfaces. The focal length is 3 to 8.7 mm at f/2.067 to
3.17. The table gives 3 positions.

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
| 1 | 3 | 2000 | 2.067 | 13.301 | 0.6 | 2.920994 |
| 2 | 6.912 | 2000 | 2.789 | 3.091 | 5.031 | 2.92683 |
| 3 | 8.7 | 2000 | 3.17 | 1.482 | 7.056 | 2.937195 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.045 | 1 | 1.66547 / 55.2 | element 1, asphere |
| 2 | 5.7 | 1.42 | air |  |
| 3 | 15.012 | 0.8 | 1.7725 / 49.6 | element 2 |
| 4 | 4.887 | 1.65 | air |  |
| 5 | 6.918 | 2 | 1.80518 / 25.5 | element 3 |
| 6 | 12.616 | d6 | air |  |
| 7 | infinity | 1 | air |  |
| 8 | 6.33 | 2.5 | 1.60602 / 57.4 | element 4, asphere |
| 9 | -14.092 | 0.1 | air | asphere |
| 10 | 12.616 | 2.2 | 1.58913 / 61.2 | element 5 |
| 11 | -12.616 | 0.6 | 1.7552 / 27.5 | element 6 |
| 12 | 4.688 | 0.36 | air |  |
| 13 | 10.181 | 1.8 | 1.58144 / 40.8 | element 7 |
| 14 | -10.181 | d14 | air |  |
| 15 | infinity | 4.5 | 1.51633 / 64.1 | plate |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.895E-04 | 1.316E-06 | -5.517E-08 | 9.98E-10 |
| 8 | 0 | -8.516E-04 | -7.125E-07 | -6.206E-06 | 1.937E-07 |
| 9 | 0 | -3.907E-05 | -1.1E-06 | -6.2E-06 | 2.532E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3 | mm | 0.012 | printed | Table 21 in text.md |
| f_2 | focal length | position 2 | 6.912 | mm | 0.0276 | printed | Table 21 in text.md |
| f_3 | focal length | position 3 | 8.7 | mm | 0.0348 | printed | Table 21 in text.md |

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
