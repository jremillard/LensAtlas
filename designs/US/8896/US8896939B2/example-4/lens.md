# Miniature camera lens, 4 elements, 1.16 mm

- lens: US8896939B2/example-4
- source: US8896939B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.16
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging
apparatus". It has 4 elements and 6 aspheric surfaces. The focal length is 1.16 mm.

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
| 1 | 17.1 | 1.4008 | 1.755 / 52.3 | element 1 |
| 2 | 4.5647 | 2.3838 | air |  |
| 3 | 6.6675 | 1.05 | 1.53391 / 55.9 | element 2, asphere |
| 4 | 1.0044 | 0.9165 | air | asphere |
| 5 | 2.0634 | 2.2001 | 1.6336 / 23.6 | element 3, asphere |
| 6 | 84.3321 | 0.247 | air | asphere |
| 7 | infinity | 0.318 | air | stop |
| 8 | -53.9833 | 1.7185 | 1.53391 / 55.9 | element 4, asphere |
| 9 | -1.1917 | 0.1324 | air | asphere |
| 10 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 11 | infinity | 2.0025 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 8.3544334E-03 | -8.0399905E-03 | -3.5020607E-04 | 8.1193344E-05 | 3.2344606E-05 | 6.8771950E-06 | 6.0019733E-07 |
| 4 | -1 | 6.3399166E-02 | -3.5075800E-02 | 1.3113222E-02 | 1.0315832E-02 | 1.1727031E-03 | -1.0961944E-03 | -8.8259714E-04 |
| 5 | -1 | -2.8151573E-02 | 6.7460203E-02 | -1.6055460E-02 | -1.5235655E-04 | 3.7908081E-03 | 1.5626078E-03 | -5.3213384E-06 |
| 6 | -1 | 2.6851062E-02 | -5.7769496E-02 | 7.4741896E-02 | 1.2817894E-01 | 5.0708516E-03 | -1.2620216E-01 | -5.6986103E-02 |
| 8 | -0.99999767 | -3.5604502E-02 | -6.9980713E-02 | -2.7259211E-01 | 1.1739710E+00 | -9.4088045E-01 | -1.1762855E+00 | -1.2958015E-01 |
| 9 | -1 | -7.0420978E-02 | 9.0961072E-02 | -7.6313938E-02 | -1.3456173E-02 | 2.1593858E-02 | 1.0028951E-02 | -2.0630332E-03 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -1.4322529E-07 | -8.9092136E-08 | -3.0753119E-08 | -6.6083126E-09 | -6.8752684E-10 | 3.3445042E-10 | 2.7847959E-10 |
| 4 | -4.7729000E-04 | -1.9213179E-04 | -3.2342815E-05 | 4.6962341E-05 | -6.1350390E-06 | -2.6281426E-06 | -6.7187873E-07 |
| 5 | -3.0216376E-04 | -1.7250228E-04 | -3.6502972E-05 | 6.2100923E-05 | 9.5788285E-07 | -1.6429810E-06 | -2.4802545E-06 |
| 6 | -5.8655217E-02 | -2.0917184E-02 | 1.6062322E-02 | 1.3200323E-01 | 1.4549135E-01 | 3.1627017E-02 | -6.9400047E-02 |
| 8 | 2.7508992E+00 | 2.6574860E+00 | -2.4187030E+00 | -4.4845308E+00 | -2.1773579E+00 | 1.4877129E+00 | 3.7827381E+00 |
| 9 | -5.1599284E-03 | -3.8565062E-03 | -6.5442043E-04 | 3.5812212E-04 | 5.5149146E-04 | 4.2539773E-04 | 2.0124978E-04 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 1.3546948E-10 | 4.2162782E-11 | 2.3311699E-12 | -7.5846738E-12 |
| 4 | 5.9129031E-08 | 2.6842531E-07 | 2.6392422E-07 | 2.1576211E-07 |
| 5 | -1.9447676E-06 | -1.2247259E-06 | -2.7154630E-07 | 4.2258858E-07 |
| 6 | 1.6921584E-01 | -2.1987059E-01 | -9.6024239E-01 | 8.8070586E-01 |
| 8 | 8.2390345E+00 | 2.4455762E-01 | -1.9020265E+01 | 1.0361449E+01 |
| 9 | 3.7908012E-05 | -2.5975570E-05 | -4.5639461E-05 | 1.1767671E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.16 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| f_element1 | focal length of element 1 in air |  | -8.66 | mm | 0.0693 | printed | lens table of Example 4 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.37 | mm | 0.019 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Taken from US9036278B2, which prints the same example, where US8896939B2 has another digit: A12 of
  surface 4 is -3.2342815E-05 (here printed -3.2344815E-05); A17 of surface 4 is 5.9129031E-08 (here
  printed 5.9129081E-08); A12 of surface 8 is -2.4187030E+00 (here printed -2.4817030E+00); A16 of
  surface 8 is 3.7827381E+00 (here printed 3.7827881E+00). The other examples of both patents show
  that these are printing faults.
