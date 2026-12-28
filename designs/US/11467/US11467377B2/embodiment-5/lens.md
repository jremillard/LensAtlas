# Miniature camera lens, 4 elements, 1.209 mm, f/1.8

- lens: US11467377B2/embodiment-5
- source: US11467377B2
- example: Embodiment 5, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.209
- f_number: 1.8
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.209 mm at
f/1.8, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.997 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.067 | air | stop |
| 2 | 0.76460811 | 0.248 | 1.535 / 56.27 | element 1, asphere |
| 3 | 31.40050163 | 0.025 | air | asphere |
| 4 | infinity | 0.109 | air |  |
| 5 | -1.078536244 | 0.246 | 1.535 / 56.27 | element 2, asphere |
| 6 | -0.424438702 | 0.074 | air | asphere |
| 7 | -0.233114515 | 0.17 | 1.642 / 22.46 | element 3, asphere |
| 8 | -0.354515302 | 0.025 | air | asphere |
| 9 | 0.498547641 | 0.17 | 1.642 / 22.46 | element 4, asphere |
| 10 | 0.427714363 | 0.193 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.13 |  |
| 12 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.550487 | 1.289244E-01 | 8.995393E+00 | -3.159649E+02 | 5.518384E+03 | -5.65907E+04 | 3.105895E+05 | -7.243784E+05 |
| 3 | -5.589746 | -7.337918E-01 | 6.236999E+00 | -2.34246E+02 | 3.125346E+03 | -2.446544E+04 | 1.020548E+05 | -2.311911E+05 |
| 5 | -2.543466 | -1.918082E+00 | 2.001528E+01 | -7.079516E+02 | 1.241027E+04 | -1.174042E+05 | 6.145034E+05 | -1.558542E+06 |
| 6 | -2.09259 | 3.321708E+00 | -7.785986E+01 | 9.434965E+02 | -1.245753E+04 | 1.350601E+05 | -7.259874E+05 | 1.407042E+06 |
| 7 | -2.781709 | 1.066918E+01 | -3.063659E+02 | 3.817722E+03 | -3.148856E+04 | 1.970077E+05 | -7.749334E+05 | 1.298253E+06 |
| 8 | -0.8719395 | 1.607406E+01 | -3.165855E+02 | 3.597163E+03 | -2.56693E+04 | 1.14944E+05 | -2.911962E+05 | 3.183284E+05 |
| 9 | -0.2942395 | -1.243419E+00 | -1.208782E+02 | 1.363545E+03 | -8.277411E+03 | 2.941998E+04 | -5.782708E+04 | 4.778228E+04 |
| 10 | -2.198422 | -4.141496E+00 | 1.84598E+00 | 7.898369E+01 | -4.608915E+02 | 1.232841E+03 | -1.677979E+03 | 9.261661E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.209 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.457 | mm | 0.0117 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.154 | mm | 0.00923 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.338 | mm | 0.0187 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -85.46 | mm | 0.684 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element4` (calculated -76.0827): very weak meniscus; printed radii,
  thickness and n=1.642 give -76.08, not -85.46 (highly sensitive to rounding of the data).
