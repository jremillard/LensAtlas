# Fisheye lens, 4 elements, 0.85 mm, f/2.9

- lens: US8611024B2/example-6
- source: US8611024B2
- example: Example 6, in text.md
- type: fisheye lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.85
- f_number: 2.9
- half_field_deg: 105
- wavelength_um: 0.54607
- reading: AI

## Description

A fisheye lens by Fujifilm for cars and security cameras. It has 4 elements; three are plastic with
aspheric surfaces. It sees more than a half sphere: 210 degrees in all.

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
- Half field: 105 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.9364 | 1.1 | 1.77620 / 49.6 | element 1 |
| 2 | 3.6321 | 1.9187 | air |  |
| 3 | -1.6747 | 1.1 | 1.53340 / 55.4 | element 2, asphere |
| 4 | -3.0406 | 0.4439 | air | asphere |
| 5 | -18.2308 | 1.5 | 1.61965 / 25.5 | element 3, asphere |
| 6 | -5.1204 | 0.6028 | air | asphere |
| 7 | infinity | 0.0572 | air | stop |
| 8 | 3.6093 | 1.3971 | 1.53340 / 55.4 | element 4, asphere |
| 9 | -1.0769 | 1.606 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 2.52736E-01 | -7.02922E-02 | 7.60268E-03 | -1.3828E-03 | -3.07335E-04 | 2.53464E-04 | -1.43721E-05 | -4.2661E-07 | 1.48539E-06 | -5.80385E-07 | -1.11525E-07 | -3.11264E-08 | -5.36088E-10 | 6.19375E-09 | 2.56661E-09 | -5.68227E-11 | -5.37297E-10 | 8.84899E-11 |
| 4 | -1 | 7.95669E-01 | -8.30161E-02 | 9.30539E-02 | 2.30522E-02 | -3.29903E-02 | -7.84195E-02 | -1.17545E-02 | 2.77576E-02 | -9.70726E-06 | 1.67504E-04 | -1.17825E-04 | -1.22839E-04 | -9.95548E-05 | -5.95826E-05 | -5.88284E-06 | 1.59735E-05 | 1.75314E-05 | -5.70999E-06 |
| 5 | -1 | 5.69772E-01 | -5.72587E-02 | -3.20389E-01 | 2.3463E-01 | 2.84172E-02 | -1.60673E-02 | -3.89972E-02 | 2.89089E-03 | 6.98253E-03 | 3.50574E-03 | 3.39266E-05 | -9.76987E-04 | -7.24161E-04 | -1.72384E-04 | 7.76195E-05 | 1.22487E-04 | 5.74794E-05 | -3.76576E-05 |
| 6 | -1 | 1.18387E-01 | 8.90837E-02 | -2.39747E-01 | 1.57563E-01 | 1.49169E-01 | -2.5127E-03 | -2.7727E-01 | -1.65293E-01 | 3.40228E-01 | 3.62878E-01 | -4.26406E-01 | -1.58022E-01 | 3.71372E-01 | -1.72999E-01 | -1.15243E-01 | 7.92883E-02 | 7.45992E-02 | -4.4522E-02 |
| 8 | -1 | -1.7705E-01 | 2.46704E+00 | -1.31581E+01 | 1.86852E+01 | 3.1723E+01 | 3.59051E+01 | -5.70229E+02 | 4.38432E+02 | 1.23849E+03 | -1.23741E+02 | -1.44797E+03 | -4.26434E+03 | -2.44421E+03 | 3.97231E+03 | 4.90443E+04 | -1.02677E+04 | -1.61194E+05 | 1.36354E+05 |
| 9 | -1 | 2.26025E-01 | -9.08215E-01 | 1.39131E+00 | -4.56479E-01 | -2.28023E-01 | -2.70178E-01 | 1.59393E-01 | 2.71349E-01 | 4.90114E-02 | -3.86469E-02 | -7.87345E-02 | -7.12486E-02 | -3.73169E-02 | -3.19576E-03 | 2.50949E-02 | 5.25043E-02 | 2.09098E-02 | -3.07445E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.85 | mm | 0.0034 | printed | table 17 |
| bf | paraxial image distance from the last surface |  | 1.606 | mm | 0.00642 | printed | table 17, with the cover glass left out (its length in air) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1 + K (KA) = 0 for all aspheric surfaces. The table has K = -1.
- The table was read by an AI from the text of the patent and traced before it was taken.
