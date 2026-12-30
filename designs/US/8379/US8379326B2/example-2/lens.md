# Wide-angle lens, 4 elements, 0.785 mm, f/2.9

- lens: US8379326B2/example-2
- source: US8379326B2
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.785
- f_number: 2.9
- half_field_deg: 103.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It
has 4 elements and 6 aspheric surfaces. The focal length is 0.785 mm at f/2.9, with a half field of
103.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 103.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.3871 | 1.1 | 1.7762 / 49.6 | element 1 |
| 2 | 4.2987 | 2 | air |  |
| 3 | 15.6586 | 1.1 | 1.5334 / 55.4 | element 2, asphere |
| 4 | 1.1349 | 0.4439 | air | asphere |
| 5 | 1.7264 | 2.3112 | 1.61965 / 25.5 | element 3, asphere |
| 6 | 46.7464 | 0.2122 | air | asphere |
| 7 | infinity | 0.2529 | air | stop |
| 8 | -3.2626 | 1.6875 | 1.5334 / 55.4 | element 4, asphere |
| 9 | -0.7205 | 1.819247 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -1 | -1.09473E-01 | 3.23296E-02 | 3.59101E-03 | -8.73955E-04 | -3.87269E-04 | -2.05997E-05 | 1.08376E-05 | 6.17565E-06 | 1.48539E-06 | -5.80385E-07 | -1.11525E-07 | -3.11264E-08 | -5.36088E-10 | 6.19375E-09 | 2.56661E-09 | -5.68227E-11 | -5.37297E-10 | 8.84899E-11 |
| 4 | -1 | 1.03196E-01 | -7.46155E-02 | -7.35290E-02 | 1.65616E-02 | 1.46194E-02 | 6.15196E-03 | 1.93076E-03 | 1.79251E-04 | -9.70726E-06 | 1.67504E-04 | -1.17825E-04 | -1.22839E-04 | -9.95548E-05 | -5.95826E-05 | -5.88284E-06 | 1.59735E-05 | 1.75314E-05 | -5.70999E-06 |
| 5 | -1 | 1.86366E-01 | -3.54391E-02 | -6.22519E-02 | -6.55950E-03 | 2.57143E-02 | 1.57593E-02 | -1.00002E-02 | -1.05116E-02 | 6.98253E-03 | 3.50574E-03 | 3.39266E-05 | -9.76987E-04 | -7.24161E-04 | -1.72387E-04 | 7.76195E-05 | 1.22487E-04 | 5.74794E-05 | -3.76576E-05 |
| 6 | -1 | 2.97260E-02 | -7.40899E-02 | -1.21869E-02 | 1.01768E-01 | 9.09993E-02 | -7.52594E-02 | -2.38486E-01 | -1.36284E-01 | 3.40228E-01 | 3.62878E-01 | -4.26406E-01 | -1.58022E-01 | 3.71372E-01 | -1.72999E-01 | -1.15243E-01 | 7.92883E-02 | 7.45992E-02 | -4.45220E-02 |
| 8 | -1 | 5.32974E-01 | -2.04000E+00 | -7.53414E+00 | 4.16763E+01 | -7.12646E+00 | -1.19580E+02 | -1.52340E+02 | 1.86795E+02 | 1.23849E+03 | -1.23741E+02 | -1.44797E+03 | -4.26434E+03 | -2.44421E+03 | 3.97231E+03 | 4.90443E+04 | -1.02677E+04 | -1.61194E+05 | 1.36354E+05 |
| 9 | -1 | 4.17383E-01 | -1.19777E+00 | 1.54683E+00 | -5.04747E-01 | -4.91451E-01 | -2.81003E-02 | 2.09002E-01 | 1.82649E-01 | 4.90114E-02 | -3.86469E-02 | -7.87345E-02 | -7.12486E-02 | -3.73169E-02 | -3.19576E-03 | 2.50949E-02 | 5.25043E-02 | 2.09098E-02 | -3.07445E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.785 | mm | 0.006 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The field is the one the patent names for the invention as a whole, not next to the table.
- Asphere: the formula of the patent is written with 1 - K c² r² under the root, so its K = 0 is -1
  here.
