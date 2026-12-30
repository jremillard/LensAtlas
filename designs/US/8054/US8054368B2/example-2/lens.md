# Miniature camera lens, 3 elements, 3.312 mm, f/2.7

- lens: US8054368B2/example-2
- source: US8054368B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.312
- f_number: 2.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujinon Corporation from the patent "Imaging system, imaging apparatus,
portable terminal apparatus, onboard apparatus, and medical apparatus". It has 3 elements and 6
aspheric surfaces. The focal length is 3.312 mm at f/2.7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.12 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.445 | 0.791 | 1.53114 / 55.4 | element 1, asphere |
| 2 | -3.395 | 0.223 | air | asphere |
| 3 | -1.56 | 0.764 | 1.63178 / 23.2 | element 2, asphere |
| 4 | -11.065 | 0.234 | air | asphere |
| 5 | 1.703 | 0.96 | 1.53114 / 55.4 | element 3, asphere |
| 6 | 1.334 | 0.396 | air | asphere |
| 7 | infinity | 0.495 | 1.52 / 55 |  |
| 8 | infinity | 0.244 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.8714701 | 9.76249E-03 | -3.207688E-02 | -1.631795E-01 | 3.346683E-01 | 7.278352E-02 | -1.0074068E+00 | -4.7470325E-01 | 3.4152905E+00 | -3.1633705E+00 | -1.4253361E+01 | 5.6194079E+00 | 6.4116708E+01 | 3.1386975E+00 | -1.5471176E+02 | -1.5838565E+00 | 2.1054242E+02 | -4.9254681E+01 | -1.0514658E+02 |
| 2 | -0.9000001 | -3.023295E-02 | -2.0760347E-01 | -6.072193E-02 | -2.130037E-01 | 5.253407E-02 | 2.422838E-02 | -3.140656E-02 | 9.130447E-02 | -2.380484E-01 | 3.6479431E-01 | 9.2530303E-01 | 1.6338034E-01 | 1.3187466E+00 | -1.0996687E+00 | 7.820894E-02 | 2.6823377E+00 | -1.6167483E+01 | 8.8029072E+00 |
| 3 | -0.8993694 | 7.041734E-02 | -6.5685088E-01 | 2.82485E-03 | 1.8052809E+00 | 2.8010794E-01 | -7.6702322E+00 | 1.6190599E-01 | 1.9863767E+01 | -5.0337009E-01 | -2.6239538E+01 | -7.354199E-02 | 1.4720314E+01 | 2.2548756E+00 | 4.0902761E-01 | 2.0799604E+00 | -5.5642871E+00 | -8.6370452E+00 | 4.8217456E+00 |
| 4 | -0.9000005 | -5.637836E-02 | -7.7217239E-01 | 3.211432E-02 | 2.3896263E+00 | 3.39539E-03 | -5.7159604E+00 | 8.306921E-02 | 1.0353357E+01 | 3.386329E-02 | -1.1674646E+01 | -5.449995E-02 | 6.2741451E+00 | -1.1930784E-01 | 2.1670653E+00 | -9.071725E-02 | -4.4924264E+00 | 5.916245E-02 | 1.5916202E+00 |
| 5 | -0.9693833 | -1.40171E-01 | -8.8195617E-01 | 1.064477E-02 | 9.5719211E-01 | 1.72657E-02 | -8.0297213E-01 | -6.7235E-04 | 4.0314453E-01 | 3.88345E-03 | -2.324472E-02 | 7.33302E-03 | -2.721805E-02 | 6.32184E-03 | -3.5338E-04 | 5.8318E-04 | -5.4253E-04 | -4.31963E-03 | -1.38795E-03 |
| 6 | -0.9561964 | -3.479559E-02 | -3.6508266E-01 | -1.863131E-02 | 2.6961061E-01 | 3.974424E-02 | 1.4562228E-01 | -4.2299635E+00 | 2.4186139E+01 | -8.2263628E+01 | 1.8743373E+02 | -3.0018131E+02 | 3.4561445E+02 | -2.8781496E+02 | 1.7195004E+02 | -7.1871738E+01 | 1.9956557E+01 | -3.3068696E+00 | 2.4744736E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.312 | mm | 0.0132 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Table 5 counts the diaphragm and numbers the six aspheric surfaces 3 to 8. They are surfaces 1 to
  6 of the lens table.
- The formula of the asphere is printed as a picture. K is taken as the printed value less 1: with
  that the rays meet, with the printed value they do not.
