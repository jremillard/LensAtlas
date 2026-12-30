# Camera lens, 4 elements, 1 mm, f/2.42

- lens: US6795253B2/embodiment-1
- source: US6795253B2
- example: Table 2 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.42
- half_field_deg: 32.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens". It has 4 elements and
6 aspheric surfaces. The focal length is 1 mm at f/2.42.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- All lengths are divided by the focal length, as in the patent.
- The patent prints the conic constant as one more than the usual one. K here is the usual one.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4963 | 0.2369 | 1.568653 / 58.7 | element 1, asphere |
| 2 | 1.0069 | 0.10531 | air | asphere |
| 3 | infinity | 0.17996 | air | stop |
| 4 | -0.5958 | 0.39086 | 1.568653 / 58.7 | element 2, asphere |
| 5 | -0.379 | 0.03277 | air | asphere |
| 6 | 0.711 | 0.26096 | 1.508692 / 56 | element 3, asphere |
| 7 | 0.4115 | 0.22377 | air | asphere |
| 8 | infinity | 0.11189 | 1.516329 / 64.1 | element 4 |
| 9 | infinity | 0.0415679 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.035497 | 1.416509E-01 | -5.419014E+00 | 9.363338E+01 | -3.618564E+02 |
| 2 | 1.712492 | 3.067998E+00 | 2.097959E+01 | 3.342231E+02 | 6.63659E+02 |
| 4 | -12.6695 | -6.880247E+00 | 2.89412E+01 | 2.229366E+02 | 1.034822E+03 |
| 5 | -0.224994 | 1.270864E+00 | 2.336903E+01 | -2.821096E+02 | 1.424845E+03 |
| 6 | -10.204 | 9.671391E+00 | -9.04655E+00 | 2.877982E+01 | -2.848722E+01 |
| 7 | -0.856 | -4.705132E+00 | 1.430551E+01 | -3.121113E+01 | 2.529566E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.005 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Doubtful: as printed the picture is not sharp. On the axis the blur is 0.018 mm for this focal
  length of 1 mm, and the oblique light misses the picture. Embodiment 2 is sharp to 0.004 mm. At
  least two aspheric numbers seem to be misprinted, probably the conic constant of surface 1 and a
  term of surface 6. No single change repairs it, so the numbers stand here as printed.
- The focal length calculated from the table is 1.004 and not 1.000, as if the indices belonged to a
  slightly shorter wavelength.
- The printed image distance is 0.05329. It is the best focus and lies 0.0117 behind the paraxial
  focus that stands in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
