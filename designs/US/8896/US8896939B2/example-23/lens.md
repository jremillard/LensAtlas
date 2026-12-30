# Miniature camera lens, 4 elements, 0.9 mm

- lens: US8896939B2/example-23
- source: US8896939B2
- example: Example 23, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.9
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging
apparatus". It has 4 elements and 6 aspheric surfaces. The focal length is 0.9 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints KA = 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.8278 | 1.25 | 1.7725 / 49.6 | element 1 |
| 2 | 4.2125 | 2.8336 | air |  |
| 3 | -1.9506 | 1.1176 | 1.53391 / 55.9 | element 2, asphere |
| 4 | 2.6472 | 0.5075 | air | asphere |
| 5 | 1.5542 | 2.3682 | 1.6336 / 23.6 | element 3, asphere |
| 6 | 199.9999 | 0.2587 | air | asphere |
| 7 | infinity | 0.2009 | air | stop |
| 8 | -9.091 | 1.7427 | 1.53391 / 55.9 | element 4, asphere |
| 9 | -0.9756 | 1.2 | air | asphere |
| 10 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.3376 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 1.2122698E-01 | -1.5391808E-02 | -1.1310211E-03 | 1.6100552E-05 | 4.7140535E-05 | 1.5202382E-05 | 5.1565113E-07 |
| 4 | -1 | 1.0134434E-01 | 1.9564144E-02 | -4.7888274E-02 | 2.5867013E-02 | 1.5280372E-02 | 2.8867398E-03 | -1.2522708E-03 |
| 5 | -1 | 2.1293579E-02 | -3.4967486E-02 | 5.3862522E-02 | -1.6168842E-03 | -1.9667203E-03 | -2.4126701E-04 | -7.4077964E-04 |
| 6 | -1 | -1.8992257E-02 | 1.7366132E-01 | -2.3534057E-01 | 5.2112737E-02 | 1.8552909E-01 | 7.8213362E-02 | -1.5933124E-01 |
| 8 | -1 | -6.0851748E-03 | -1.3860315E-01 | -8.7651608E-01 | 4.2530856E+00 | -4.4239455E+00 | -7.0551584E+00 | -5.2863607E-01 |
| 9 | -1 | 9.1393117E-03 | -2.1857621E-02 | -2.3860851E-02 | -1.9307445E-02 | 5.2533825E-02 | 2.0377416E-02 | -2.3639621E-02 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -7.7737084E-07 | -2.8713827E-07 | -7.3754543E-08 | 4.0863546E-09 | 7.7410874E-09 | 2.4728386E-09 | 9.8382699E-10 |
| 4 | -1.5025692E-03 | -8.8779349E-04 | -3.8544104E-04 | -1.0121616E-04 | 1.4384953E-05 | 3.0514916E-05 | 3.4476114E-05 |
| 5 | -3.2523553E-04 | 3.7245701E-04 | 1.2782920E-04 | 1.5497807E-05 | -1.1465342E-05 | -9.4093863E-06 | -5.1098939E-06 |
| 6 | -3.0495393E-01 | -3.1008870E-01 | -1.1326771E-01 | 3.4408415E-01 | 9.6065666E-01 | 9.1216148E-01 | 1.3713761E+00 |
| 8 | 2.9711656E+01 | 3.5367037E+01 | -4.9224855E+01 | -1.1319545E+02 | -7.0174265E+01 | 6.8172788E+01 | 2.2464106E+02 |
| 9 | -3.3173528E-02 | -2.0551167E-02 | 1.6091656E-03 | 1.6216750E-02 | 1.7359288E-02 | 1.0345716E-02 | -1.3171602E-05 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -1.0275973E-10 | -1.0406251E-10 | -2.5737160E-11 | 7.7943813E-12 |
| 4 | 2.0454756E-05 | 6.8842829E-06 | -2.4711604E-06 | -3.4993937E-06 |
| 5 | -4.3702318E-06 | -7.6964885E-06 | -2.1391669E-07 | 1.9374794E-06 |
| 6 | -2.0090641E+00 | -2.3622314E+00 | -5.7354777E+00 | 7.6898338E+00 |
| 8 | 6.1241420E+02 | 1.5523300E+02 | -2.4877269E+03 | 1.5817092E+03 |
| 9 | -8.3417454E-03 | -9.8424635E-03 | -6.1108055E-03 | 8.9355225E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.9 | mm | 0.051 | printed | lens table of Example 23 in text.md |
| f_element1 | focal length of element 1 in air |  | -7.44 | mm | 0.0595 | printed | lens table of Example 23 in text.md |
| f_element2 | focal length of element 2 in air |  | -1.94 | mm | 0.0155 | printed | lens table of Example 23 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Taken from US9036278B2, which prints the same example, where US8896939B2 has another digit: A12 of
  surface 5 is 1.2782920E-04 (here printed 1.2732920E-04). The other examples of both patents show
  that these are printing faults.
- Corrected on 2026-12-30: the thickness of surface 8 is 1.7427; LensAtlas had 1.742 before, because
  a digit was lost in reading. Text of the patent.
