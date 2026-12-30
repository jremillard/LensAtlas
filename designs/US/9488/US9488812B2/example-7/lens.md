# Zoom lens, 9 elements, -4.063 mm, f/2.8

- lens: US9488812B2/example-7
- source: US9488812B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: -4.063
- f_number: 2.8
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens from the patent "Imaging optics". It has 9 elements and 18 aspheric surfaces. The
focal length is -4.063 mm at f/2.8, with a half field of 35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2, the rear side of the prism.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | -4.063 | 2.8 | 35 | 2.1462235 | 0.6178767 | 2.7002593 | 3.3309219 |
| 2 | not given | not given | not given | 0.7959062 | 1.9681939 | 1.3499421 | 4.6812391 |
| 3 | not given | not given | not given | 0.1997339 | 2.5643663 | 0.7537697 | 5.2774115 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4 | 1.5168 / 64.2 |  |
| 2 | infinity | d2 | air |  |
| 3 | 12.6001285 | 1.8618164 | 1.497 / 81.61 | element 1, asphere |
| 4 | -2.4284901 | 0.1000558 | air | asphere |
| 5 | 5.1981612 | 0.8151989 | 1.72916 / 54.67 | element 2, asphere |
| 6 | 4.0406229 | 0.1317719 | air | asphere |
| 7 | 6.1672123 | 0.5000621 | 1.84666 / 23.78 | element 3, asphere |
| 8 | 2.5408776 | d8 | air | asphere |
| 9 | 7.0903482 | 2.0309815 | 1.72916 / 54.67 | element 4, asphere |
| 10 | -1.0205849 | 0.0999677 | air | asphere |
| 11 | 2.0981862 | 0.5002233 | 1.84666 / 23.78 | element 5, asphere |
| 12 | 0.6066385 | 0.6924815 | air | asphere |
| 13 | 1.8469872 | 1.5414085 | 1.834 / 37.34 | element 6, asphere |
| 14 | -4.7293457 | d14 | air | asphere |
| 15 | -1.2056392 | 0.5003516 | 1.69895 / 30.05 | element 7, asphere |
| 16 | 5.2124305 | 0.1017965 | air | asphere |
| 17 | 5.6816834 | 1.150607 | 1.72916 / 54.67 | element 8, asphere |
| 18 | -2.6666111 | 0.0999953 | air | asphere |
| 19 | 1.8941035 | 5.6019242 | 1.497 / 81.61 | element 9, asphere |
| 20 | -10.9930092 | d20 | air | asphere |
| 21 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 22 | infinity | 1.1735813 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 5.98E+00 | -4.41E-03 | -7.71E-03 | 1.97E-03 | -1.37E-04 | -6.81E-06 | 5.21E-07 |
| 4 | -1.16E-01 | -5.61E-04 | -1.53E-03 | -1.87E-04 | 1.72E-04 | -1.75E-05 | 5.97E-07 |
| 5 | 1.57E+00 | -3.55E-02 | 2.75E-03 | -1.57E-04 | 3.38E-05 | -2.42E-06 | 3.76E-08 |
| 6 | 1.06E+00 | -7.31E-02 | 1.31E-02 | -2.48E-03 | 3.04E-04 | -1.91E-05 | 5.35E-07 |
| 7 | 3.32E+00 | -4.80E-02 | 6.06E-03 | -1.04E-03 | 1.41E-04 | -9.36E-06 | 3.08E-07 |
| 8 | -8.13E-01 | -2.88E-02 | 3.10E-03 | -2.43E-04 | -4.12E-06 | 2.00E-06 | -4.74E-08 |
| 9 | 3.03E+00 | -2.37E-03 | -4.86E-03 | 1.04E-03 | -9.09E-05 | 4.25E-06 | -8.59E-08 |
| 10 | -4.63E+00 | -4.81E-03 | -1.96E-03 | 4.36E-04 | -2.27E-05 | 4.54E-07 | 2.84E-09 |
| 11 | -1.16E+01 | -5.12E-02 | 1.81E-02 | -2.13E-03 | 1.08E-04 | -2.70E-06 | 5.38E-08 |
| 12 | -2.40E+00 | -5.94E-02 | 2.02E-02 | -1.93E-03 | -8.55E-05 | 1.99E-05 | -6.24E-07 |
| 13 | -1.98E+01 | 4.41E-02 | -1.34E-02 | 1.89E-03 | -9.73E-05 | 1.37E-06 | -2.88E-08 |
| 14 | -6.18E+00 | 5.78E-03 | 2.74E-03 | -1.30E-03 | 2.79E-04 | -2.63E-05 | 9.19E-07 |
| 15 | -8.56E-01 | 7.68E-02 | -5.10E-02 | 4.08E-02 | -1.72E-02 | 3.54E-03 | -2.93E-04 |
| 16 | -1.75E+01 | -4.66E-02 | -1.47E-03 | 1.33E-02 | -5.40E-03 | 8.69E-04 | -5.00E-05 |
| 17 | -1.95E-01 | -4.35E-02 | 5.03E-03 | 4.24E-03 | -2.03E-03 | 3.50E-04 | -2.08E-05 |
| 18 | -1.60E+00 | -2.80E-04 | 9.32E-04 | -2.10E-05 | -3.07E-04 | 8.12E-05 | -5.27E-06 |
| 19 | -9.59E-01 | -8.20E-03 | 1.63E-03 | -2.44E-04 | -6.22E-05 | 3.61E-05 | -4.59E-06 |
| 20 | 4.92E+00 | 1.37E-03 | 2.10E-02 | -1.82E-02 | 1.01E-02 | -2.50E-03 | 2.43E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -4.063 | mm | 0.0163 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal lengths of the positions M and T are not printed; the zoom ratio is 2.8.
