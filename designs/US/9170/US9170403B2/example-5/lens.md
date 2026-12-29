# Miniature camera lens, 5 elements, 2.72 mm

- lens: US9170403B2/example-5
- source: US9170403B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.72
- f_number: 2.17
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
2.72 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.41157 | 0.409 | 1.53391 / 55.89 | element 1, asphere |
| 2 | 7.83316 | 0.047 | air | asphere |
| 3 | infinity | 0.302 | air | stop |
| 4 | -9.63921 | 0.295 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 5.35683 | 0.115 | air | asphere |
| 6 | 2.26814 | 0.213 | 1.53391 / 55.89 | element 3, asphere |
| 7 | 3.21544 | 0.223 | air | asphere |
| 8 | 6.20415 | 0.602 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -0.78285 | 0.112 | air | asphere |
| 10 | -2.66338 | 0.417 | 1.53391 / 55.89 | element 5, asphere |
| 11 | 0.80756 | 0.47 | air | asphere |
| 12 | infinity | 0.11 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.229 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.138536 | -5.09509E-03 | 2.23507E-01 | -2.12393E+00 | 8.10613E+00 | -1.58666E+01 | 1.4638E+01 | -3.96423E+00 |
| 2 | 22.8095 | -6.61534E-03 | -2.29125E-02 | -2.48891E-01 | -3.03516E-01 | 1.84348E+00 | -2.46424E+00 | -5.54259E-01 |
| 4 | -2555.08 | 1.02185E-01 | -1.94069E+00 | 9.49459E+00 | -3.2976E+01 | 7.67101E+01 | -1.03945E+02 | 7.41775E+01 |
| 5 | 17.2734 | 2.55975E-01 | -2.50561E+00 | 1.01713E+01 | -2.92406E+01 | 5.48806E+01 | -6.26628E+01 | 3.8437E+01 |
| 6 | -1.351986 | 1.50364E-01 | -1.20517E+00 | 4.79008E-01 | 4.04869E+00 | -9.55242E+00 | 9.51499E+00 | -3.99361E+00 |
| 7 | 3.32953 | -1.49361E-02 | 3.22945E-01 | -6.90963E+00 | 2.33051E+01 | -4.16833E+01 | 4.15293E+01 | -2.14324E+01 |
| 8 | -0.322087 | 1.72561E-01 | -8.41689E-01 | 1.36186E+00 | -2.04778E+00 | 1.9693E+00 | -1.72481E+00 | 4.81744E-01 |
| 9 | -1.216841 | 8.93319E-02 | 1.24624E-01 | -5.98993E-02 | 8.83933E-01 | -2.6271E+00 | 2.6857E+00 | -1.12118E+00 |
| 10 | -7.01381 | -2.16995E-03 | -1.36318E+00 | 2.19125E+00 | -7.40646E-01 | -8.70344E-01 | 8.65297E-01 | -2.57524E-01 |
| 11 | -7.46887 | 9.70323E-02 | -9.20764E-01 | 1.33191E+00 | -6.98153E-01 | -5.32152E-02 | 1.8512E-01 | -6.10171E-02 |

| surface | A10 |
|---|---|
| 1 | -1.71535E+00 |
| 2 | 1.62019E+00 |
| 4 | -2.05387E+01 |
| 5 | -9.50774E+00 |
| 6 | 1.95667E-01 |
| 7 | 4.46431E+00 |
| 8 | 3.0486E-01 |
| 9 | 1.678E-01 |
| 10 | 1.94953E-02 |
| 11 | 5.52565E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.72 | mm | 0.0109 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.77 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
