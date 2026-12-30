# Camera lens, 9 elements, -4.063 mm, f/2.8

- lens: US9488812B2/table-12
- source: US9488812B2
- example: Table 12, in text.md
- type: camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -4.063
- f_number: 2.8
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens from the patent "Imaging optics". It has 9 elements and 18 aspheric surfaces. The
focal length is -4.063 mm at f/2.8, with a half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4 | 1.5168 / 64.2 |  |
| 2 | infinity | 2.1462235 | air |  |
| 3 | 12.6001285 | 1.8618164 | 1.497 / 81.61 | element 1, asphere |
| 4 | -2.4284901 | 0.1000558 | air | asphere |
| 5 | 5.1981612 | 0.8151989 | 1.72916 / 54.67 | element 2, asphere |
| 6 | 4.0406229 | 0.1317719 | air | asphere |
| 7 | 6.1672123 | 0.5000621 | 1.84666 / 23.78 | element 3, asphere |
| 8 | 2.5408776 | 0.6178767 | air | asphere |
| 9 | 7.0903482 | 2.0309815 | 1.72916 / 54.67 | element 4, asphere |
| 10 | -1.0205849 | 0.0999677 | air | asphere |
| 11 | 2.0981862 | 0.5002233 | 1.84666 / 23.78 | element 5, asphere |
| 12 | 0.6066385 | 0.6924815 | air | asphere |
| 13 | 1.8469872 | 1.5414085 | 1.834 / 37.34 | element 6, asphere |
| 14 | -4.7293457 | 2.7002593 | air | asphere |
| 15 | -1.2056392 | 0.5003516 | 1.69895 / 30.05 | element 7, asphere |
| 16 | 5.2124305 | 0.1017965 | air | asphere |
| 17 | 5.6816834 | 1.150607 | 1.72916 / 54.67 | element 8, asphere |
| 18 | -2.6666111 | 0.0999953 | air | asphere |
| 19 | 1.8941035 | 5.6019242 | 1.497 / 81.61 | element 9, asphere |
| 20 | -10.9930092 | 3.3309219 | air | asphere |
| 21 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 22 | infinity | 1.1735813 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 5.98 | -0.00441 | -0.00771 | 0.00197 | -1.37E-04 | -6.81E-06 | 5.21E-07 |
| 4 | -0.116 | -5.61E-04 | -0.00153 | -1.87E-04 | 1.72E-04 | -1.75E-05 | 5.97E-07 |
| 5 | 1.57 | -0.0355 | 0.00275 | -1.57E-04 | 3.38E-05 | -2.42E-06 | 3.76E-08 |
| 6 | 1.06 | -0.0731 | 0.0131 | -0.00248 | 3.04E-04 | -1.91E-05 | 5.35E-07 |
| 7 | 3.32 | -0.048 | 0.00606 | -0.00104 | 1.41E-04 | -9.36E-06 | 3.08E-07 |
| 8 | -0.813 | -0.0288 | 0.0031 | -2.43E-04 | -4.12E-06 | 2E-06 | -4.74E-08 |
| 9 | 3.03 | -0.00237 | -0.00486 | 0.00104 | -9.09E-05 | 4.25E-06 | -8.59E-08 |
| 10 | -4.63 | -0.00481 | -0.00196 | 4.36E-04 | -2.27E-05 | 4.54E-07 | 2.84E-09 |
| 11 | -11.6 | -0.0512 | 0.0181 | -0.00213 | 1.08E-04 | -2.7E-06 | 5.38E-08 |
| 12 | -2.4 | -0.0594 | 0.0202 | -0.00193 | -8.55E-05 | 1.99E-05 | -6.24E-07 |
| 13 | -19.8 | 0.0441 | -0.0134 | 0.00189 | -9.73E-05 | 1.37E-06 | -2.88E-08 |
| 14 | -6.18 | 0.00578 | 0.00274 | -0.0013 | 2.79E-04 | -2.63E-05 | 9.19E-07 |
| 15 | -0.856 | 0.0768 | -0.051 | 0.0408 | -0.0172 | 0.00354 | -2.93E-04 |
| 16 | -17.5 | -0.0466 | -0.00147 | 0.0133 | -0.0054 | 8.69E-04 | -5E-05 |
| 17 | -0.195 | -0.0435 | 0.00503 | 0.00424 | -0.00203 | 3.5E-04 | -2.08E-05 |
| 18 | -1.6 | -2.8E-04 | 9.32E-04 | -2.1E-05 | -3.07E-04 | 8.12E-05 | -5.27E-06 |
| 19 | -0.959 | -0.0082 | 0.00163 | -2.44E-04 | -6.22E-05 | 3.61E-05 | -4.59E-06 |
| 20 | 4.92 | 0.00137 | 0.021 | -0.0182 | 0.0101 | -0.0025 | 2.43E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -4.063 | mm | 0.0163 | printed | lens table of Table 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The aspheric terms were missing or wrong here. The table is now complete, from the text of the
  patent.
