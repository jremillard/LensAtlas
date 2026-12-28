# Camera lens, 6 elements, 6.503 mm, f/1.6

- lens: US10139590B2/example-4
- source: US10139590B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.503
- f_number: 1.6
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 6.503 mm at f/1.6, with a half field of 38.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.00099 | 0.8 | 1.58913 / 61.13 | element 1 |
| 2 | 5.87866 | 1.442 | air |  |
| 3 | 15.98098 | 2.241 | 1.755 / 52.32 | element 2 |
| 4 | -58.12316 | 1.575 | air |  |
| 5 | infinity | -0.299 | air | stop |
| 6 | 9.34195 | 3.207 | 1.755 / 52.32 | element 3 |
| 7 | -12.30363 | 0.15 | air |  |
| 8 | 11.09745 | 0.75 | 1.6336 / 23.61 | element 4, asphere |
| 9 | 4.78907 | 0.202 | air | asphere |
| 10 | 6.03036 | 3.944 | 1.53156 / 55.12 | element 5, asphere |
| 11 | -6.66667 | 0.706 | air | asphere |
| 12 | -7.40234 | 1.647 | 1.6336 / 23.61 | element 6, asphere |
| 13 | 348.16478 | 0.5 | air | asphere |
| 14 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 15 | infinity | 2.96 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 8 | -5.9944319 | -9.5659648E-19 | -2.9083043E-03 | -3.7418935E-04 | 3.8344217E-04 | 9.8097355E-05 | -1.0301517E-04 | -5.6641325E-06 |
| 9 | -0.36051067 | -4.27435E-17 | -3.4671969E-03 | 1.5822128E-03 | 1.1603818E-03 | -1.9833712E-04 | -3.2788528E-04 | -2.1391664E-05 |
| 10 | 0.0742736 | -9.6056684E-18 | 5.9884842E-04 | 2.3274874E-03 | 4.2346243E-04 | -2.0507391E-04 | -2.0803166E-04 | 7.6985591E-06 |
| 11 | -5.9532357 | -1.8651424E-18 | 7.8171071E-03 | -1.1528104E-03 | -9.8711024E-04 | 6.7560419E-04 | -3.9866319E-05 | -9.539004E-05 |
| 12 | -5.9159295 | 2.8418413E-18 | 1.547607E-02 | -2.5474922E-04 | -4.8249285E-03 | 1.9744677E-03 | 2.8079053E-04 | -4.0968499E-04 |
| 13 | 2.7747755 | -3.5573997E-17 | 1.1899661E-02 | -2.3553584E-03 | -1.0970347E-03 | 8.9928711E-04 | -2.3843648E-04 | 1.2044925E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 8 | 9.7579996E-06 | 1.6355916E-06 | -9.0061115E-07 | -7.35057E-08 | 3.5265204E-08 | 1.2424844E-09 | -5.2658029E-10 |
| 9 | 6.3249074E-05 | -1.6114846E-06 | -3.979592E-06 | 6.3128791E-08 | 1.3504653E-07 | -1.3611728E-09 | -1.7597228E-09 |
| 10 | 3.208483E-05 | -1.5166325E-06 | -1.8262163E-06 | 5.0724801E-08 | 5.495744E-08 | -7.9835785E-10 | -6.4104696E-10 |
| 11 | 1.8424683E-05 | 5.0580043E-06 | -1.0785462E-06 | -1.6465192E-07 | 3.2311419E-08 | 1.9359987E-09 | -3.6066282E-10 |
| 12 | 4.2795538E-05 | 3.4177218E-05 | -6.9470856E-06 | -1.2920513E-06 | 3.5455598E-07 | 1.8293899E-08 | -6.2728574E-09 |
| 13 | -3.6278611E-07 | 3.7819919E-06 | -6.139115E-07 | -3.6209486E-08 | 9.2817683E-09 | 1.3001623E-10 | -5.6615547E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.503 | mm | 0.026 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.053 | mm | 0.0162 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
