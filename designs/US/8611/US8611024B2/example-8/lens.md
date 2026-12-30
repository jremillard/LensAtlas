# Fisheye lens, 4 elements, 0.815 mm, f/2.9

- lens: US8611024B2/example-8
- source: US8611024B2
- example: Example 8, in text.md
- type: fisheye lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.815
- f_number: 2.9
- half_field_deg: 103.2
- wavelength_um: 0.54607
- reading: AI

## Description

A fisheye lens by Fujifilm for cars and security cameras. It has 4 elements; three are plastic with
aspheric surfaces. It sees more than a half sphere: 206.4 degrees in all.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at the e line (546.07 nm), Abbe number at the d line, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 103.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.6535 | 1.1 | 1.77620 / 49.6 | element 1 |
| 2 | 3.9438 | 1.8673 | air |  |
| 3 | -1.2104 | 1.1 | 1.53340 / 55.4 | element 2, asphere |
| 4 | -1.7265 | 0.4439 | air | asphere |
| 5 | -11.1414 | 2.1487 | 1.61965 / 25.5 | element 3, asphere |
| 6 | -10.7456 | 0.5063 | air | asphere |
| 7 | infinity | 0.05 | air | stop |
| 8 | 5.0319 | 1.3221 | 1.53340 / 55.4 | element 4, asphere |
| 9 | -1.0267 | 1.763 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 3.31255E-01 | -6.86597E-02 | 1.22122E-03 | -7.9276E-04 | -3.89814E-04 | 2.73299E-04 | -1.20092E-05 | 2.21411E-07 | 1.48539E-06 | -5.80385E-07 | -1.11525E-07 | -3.11264E-08 | -5.36088E-10 | 6.19375E-09 | 2.56661E-09 | -5.68227E-11 | -5.37297E-10 | 8.84899E-11 |
| 4 | -1 | 7.81642E-01 | -2.18697E-01 | 1.6387E-01 | 4.59994E-02 | -9.20271E-03 | -6.45529E-02 | -1.89167E-02 | 2.25844E-02 | -9.70726E-06 | 1.67504E-04 | -1.17825E-04 | -1.22839E-04 | -9.95548E-05 | -5.95826E-05 | -5.88284E-06 | 1.59735E-05 | 1.75314E-05 | -5.70999E-06 |
| 5 | -1 | 4.27991E-01 | 1.0786E-01 | -4.08242E-01 | 1.59613E-01 | 1.0381E-01 | -2.18327E-02 | -4.21986E-02 | 2.67094E-03 | 6.98253E-03 | 3.50574E-03 | 3.39266E-05 | -9.76987E-04 | -7.24161E-04 | -1.72384E-04 | 7.76195E-05 | 1.22487E-04 | 5.74794E-05 | -3.76576E-05 |
| 6 | -1 | 2.32984E-02 | 1.71325E-01 | -2.84036E-01 | 2.20044E-01 | 1.31562E-01 | 1.37335E-02 | -3.03469E-01 | -1.76744E-01 | 3.40228E-01 | 3.62878E-01 | -4.26406E-01 | -1.58022E-01 | 3.71372E-01 | -1.72999E-01 | -1.15243E-01 | 7.92883E-02 | 7.45992E-02 | -4.4522E-02 |
| 8 | -1 | -3.4909E-01 | 3.42991E+00 | -1.41126E+01 | 1.45937E+01 | 3.59451E+01 | 3.41639E+01 | -5.10499E+02 | 3.45651E+02 | 1.23849E+03 | -1.23741E+02 | -1.44797E+03 | -4.26434E+03 | -2.44421E+03 | 3.97231E+03 | 4.90443E+04 | -1.02677E+04 | -1.61194E+05 | 1.36354E+05 |
| 9 | -1 | 5.36391E-02 | -2.01475E-01 | 3.44064E-01 | -5.4527E-02 | -2.26957E-02 | -4.3074E-01 | 2.35697E-01 | 2.35376E-01 | 4.90114E-02 | -3.86469E-02 | -7.87345E-02 | -7.12486E-02 | -3.73169E-02 | -3.19576E-03 | 2.50949E-02 | 5.25043E-02 | 2.09098E-02 | -3.07445E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.815 | mm | 0.00326 | printed | table 17 |
| bf | paraxial image distance from the last surface |  | 1.763 | mm | 0.00705 | printed | table 17, with the cover glass left out (its length in air) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1 + K (KA) = 0 for all aspheric surfaces. The table has K = -1.
- The table was read by an AI from the text of the patent and traced before it was taken.
