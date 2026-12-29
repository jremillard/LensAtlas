# Miniature camera lens, 7 elements, 7.126 mm

- lens: US9383553B2/example-3
- source: US9383553B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.126
- f_number: 2.49
- half_field_deg: 42.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 7 elements and 14 aspheric surfaces. The focal length is
7.126 mm.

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
- Half field: 42.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.91232 | 0.794 | 1.6893 / 53.08 | element 1, asphere |
| 2 | 9.89903 | 0.05 | air | asphere |
| 3 | infinity | 0.15 | air | stop |
| 4 | 21.23586 | 0.623 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 8.62192 | 0.238 | air | asphere |
| 6 | 53.0783 | 0.565 | 1.54492 / 55.89 | element 3, asphere |
| 7 | -12.76496 | 0.158 | air | asphere |
| 8 | 13.70121 | 0.623 | 1.63351 / 23.63 | element 4, asphere |
| 9 | 12.87909 | 0.79 | air | asphere |
| 10 | -2.90189 | 1.37 | 1.54492 / 55.89 | element 5, asphere |
| 11 | -1.72231 | 0.15 | air | asphere |
| 12 | 4.94212 | 0.81 | 1.63351 / 23.63 | element 6, asphere |
| 13 | 2.47494 | 0.539 | air | asphere |
| 14 | 23.83331 | 0.691 | 1.54492 / 55.89 | element 7, asphere |
| 15 | 5.96949 | 0.762 | air | asphere |
| 16 | infinity | 0.25 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.141 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.5466241 | -6.9254467E-04 | 8.6242045E-03 | -1.0193799E-02 | 1.4661297E-02 | -1.3103615E-02 | 5.2845448E-03 | -5.8283721E-04 |
| 2 | -4.5953646 | 8.8507891E-04 | -2.1073227E-02 | 8.8721533E-03 | -1.4937749E-02 | 1.6887794E-02 | -1.1431342E-02 | 4.4059443E-03 |
| 4 | -21.08018 | 9.3702688E-05 | -3.1546875E-02 | 9.3420621E-03 | -1.5716417E-02 | 2.1154896E-02 | -9.7034855E-03 | 2.3027658E-03 |
| 5 | -17.859684 | 2.1106329E-03 | -3.1837691E-02 | 3.3909275E-02 | -6.1609137E-02 | 6.4192957E-02 | -3.9595844E-02 | 1.5168355E-02 |
| 6 | 0.1649951 | 1.0899523E-03 | -1.1522019E-02 | 1.9027739E-02 | -3.2429194E-02 | 1.3262591E-02 | -3.4490645E-03 | 9.2809128E-04 |
| 7 | 25.395787 | -2.6411626E-03 | -3.0425772E-02 | -5.3756394E-02 | 1.3824126E-01 | -1.3232453E-01 | 5.9775599E-02 | -1.341338E-02 |
| 8 | 35.301379 | -2.2344844E-03 | -7.87718E-02 | -1.6190427E-02 | 4.9915645E-02 | -2.8353965E-02 | 6.4379267E-04 | 2.5911843E-03 |
| 9 | 15.081945 | -2.5962135E-03 | -2.7957055E-02 | -2.2440008E-02 | 2.7055945E-02 | -1.3540269E-02 | 4.5782233E-03 | -1.1617614E-03 |
| 10 | -1.76345529 | -1.5349933E-03 | 5.6786581E-03 | -7.6568677E-03 | -3.3597322E-03 | 1.2712526E-03 | 7.7685406E-04 | -6.0206673E-06 |
| 11 | -0.71206682 | -1.0971488E-03 | 4.2116401E-02 | -2.2284157E-02 | 3.1392298E-04 | 3.4846345E-03 | -8.5071235E-04 | -7.0558497E-05 |
| 12 | 0.3252638 | 2.3273834E-03 | -3.0642071E-02 | -1.3388347E-03 | 4.6885906E-03 | -6.6869582E-04 | -3.1218258E-04 | 4.6930977E-05 |
| 13 | -7.7460766 | -3.5559466E-03 | -1.8520034E-02 | 3.9679505E-03 | 9.859706E-04 | -5.4234136E-04 | 3.1102388E-05 | 1.5759526E-05 |
| 14 | 11.1636 | 4.3037193E-03 | -4.4550651E-02 | 2.1675867E-02 | -2.0299765E-03 | -8.4762822E-04 | 2.1508676E-04 | -1.4375344E-05 |
| 15 | -26.723017 | 3.5315106E-03 | -2.5394332E-02 | 1.2960885E-02 | -2.1155179E-03 | -1.7749649E-04 | 1.0728771E-04 | -1.4591377E-05 |

| surface | A10 |
|---|---|
| 1 | -2.2140701E-04 |
| 2 | -7.8791592E-04 |
| 4 | -3.6255069E-04 |
| 5 | -2.8529533E-03 |
| 6 | -7.5202552E-05 |
| 7 | 1.4420466E-03 |
| 8 | -2.1908622E-04 |
| 9 | 2.0493591E-04 |
| 10 | -6.5019129E-05 |
| 11 | 5.0571581E-05 |
| 12 | 5.401333E-06 |
| 13 | -1.9749194E-06 |
| 14 | 2.5356677E-08 |
| 15 | 7.2658843E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.126 | mm | 0.0285 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.068 | mm | 0.00827 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
