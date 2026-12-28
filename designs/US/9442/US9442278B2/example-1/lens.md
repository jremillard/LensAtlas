# Wide-angle lens, 14 elements, 10.33 mm, f/4.12

- lens: US9442278B2/example-1
- source: US9442278B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.33
- f_number: 4.12
- half_field_deg: 56
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has
14 elements and 8 aspheric surfaces. The focal length is 10.33 mm at f/4.12, with a half field of 56
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.9076 | 1.7 | 1.754999 / 52.32 | element 1 |
| 2 | 17.1234 | 4 | air |  |
| 3 | 35.6783 | 1.5 | 1.74025 / 49.12 | element 2, asphere |
| 4 | 11.9671 | 8.68 | air | asphere |
| 5 | -39.7818 | 1.3 | 1.592824 / 68.63 | element 3 |
| 6 | 44.8286 | 0.1 | air |  |
| 7 | 32.2764 | 4.67 | 1.882997 / 40.76 | element 4 |
| 8 | -67.7357 | 25.91 | air |  |
| 9 | infinity | 1.3 | air | stop |
| 10 | 22.3243 | 3 | 1.581029 / 59.23 | element 5, asphere |
| 11 | -3623.6878 | 1.3 | air | asphere |
| 12 | 577.6778 | 0.71 | 1.816 / 46.62 | element 6 |
| 13 | 16.619 | 3.8 | 1.733937 / 51.47 | element 7 |
| 14 | -41.8885 | 3.75 | air |  |
| 15 | -27.941 | 0.71 | 1.772499 / 49.6 | element 8 |
| 16 | 26.182 | 3.06 | 1.496999 / 81.54 | element 9 |
| 17 | -39.844 | 1.97 | air |  |
| 18 | 18.4297 | 5 | 1.497103 / 81.56 | element 10, asphere |
| 19 | -17.5629 | 1.3 | air | asphere |
| 20 | 220.7677 | 0.91 | 1.804 / 46.58 | element 11 |
| 21 | 10.652 | 6.3 | 1.496999 / 81.54 | element 12 |
| 22 | -83.55 | 1 | 1.696797 / 55.53 | element 13 |
| 23 | 49.9738 | 2 | air |  |
| 24 | 416.7292 | 4 | 1.6935 / 53.18 | element 14, asphere |
| 25 | -48.3381 | 5 | air | asphere |
| 26 | infinity | 2.85 | 1.516798 / 64.2 |  |
| 27 | infinity | 7.6391 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 2.584318E-04 | -7.8805637E-06 | -3.5980953E-06 | 1.6095961E-07 | 2.2978051E-08 | -1.5416422E-09 |
| 4 | -4.298432 | -4.4558881E-06 | 5.5484444E-04 | -1.2840395E-05 | -4.0404631E-06 | -2.0257653E-07 | 4.3385992E-08 | 2.035652E-09 |
| 10 | 0 | 0 | 1.9450862E-06 | -2.6510883E-05 | 9.2762597E-06 | -1.0108176E-06 | -1.3268194E-07 | 3.3304332E-08 |
| 11 | 0 | 0 | 4.3055171E-05 | -4.7563942E-05 | 1.5741695E-05 | -1.3970041E-06 | -3.3239681E-07 | 6.9972366E-08 |
| 18 | 0 | 0 | 1.3578295E-05 | -9.1406993E-06 | 5.1811411E-07 | 3.2116393E-07 | -3.7667873E-08 | -3.113606E-09 |
| 19 | 0 | 0 | 8.328714E-05 | 9.4589682E-06 | -3.5236718E-06 | 5.8093125E-07 | -1.2202069E-09 | -9.8162042E-09 |
| 24 | 0 | 0 | -1.4524716E-04 | 4.0453268E-05 | -3.4384459E-06 | -1.8524677E-08 | 1.820492E-08 | -3.5828397E-10 |
| 25 | 0 | 0 | -1.0149458E-04 | 1.7019957E-05 | 1.5504919E-06 | -4.6722636E-07 | 2.4336798E-08 | 1.3179759E-09 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 3 | -4.0438312E-11 | 5.0566122E-12 | -9.9545849E-14 |
| 4 | -2.8487869E-10 | -3.3536803E-12 | 5.65287E-13 |
| 10 | -6.2858817E-10 | -2.6696016E-10 | 1.4450909E-11 |
| 11 | -5.4620266E-10 | -7.1336476E-10 | 4.1858983E-11 |
| 18 | 5.4785448E-10 | 8.4337876E-12 | -2.38651E-12 |
| 19 | 6.926661E-10 | 4.324088E-11 | -4.4223065E-12 |
| 24 | -4.3555141E-11 | 4.8895266E-13 | 5.6568011E-14 |
| 25 | -1.3035736E-10 | -1.321871E-13 | 1.4069497E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.33 | mm | 0.0413 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
