# Miniature camera lens, 4 elements, 0.86 mm

- lens: US9036278B2/example-13
- source: US9036278B2
- example: Example 13, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.86
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging device".
It has 4 elements and 6 aspheric surfaces. The focal length is 0.86 mm.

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
| 1 | 17.0021 | 1.25 | 1.7725 / 49.6 | element 1 |
| 2 | 4.4761 | 2.7914 | air |  |
| 3 | -2.1 | 1.1501 | 1.53391 / 55.9 | element 2, asphere |
| 4 | 2.7174 | 0.549 | air | asphere |
| 5 | 1.6402 | 2.4485 | 1.6336 / 23.6 | element 3, asphere |
| 6 | 29.2099 | 0.3225 | air | asphere |
| 7 | infinity | 0.2039 | air | stop |
| 8 | -30.2143 | 1.7942 | 1.53391 / 55.9 | element 4, asphere |
| 9 | -0.9274 | 1 | air | asphere |
| 10 | infinity | 0.545 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.4625 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 1.0609687E-01 | -1.4410552E-02 | -8.2832053E-04 | 7.0213835E-05 | 5.3995669E-05 | 1.5155698E-05 | 6.6987875E-08 |
| 4 | -1 | 1.0158327E-01 | 4.1240748E-02 | -5.8904203E-02 | 2.2537482E-02 | 1.5569863E-02 | 3.6761736E-03 | -7.5881504E-04 |
| 5 | -1 | 4.2162078E-02 | -4.6860753E-02 | 6.2807764E-02 | -6.3129083E-04 | -3.3383056E-03 | -1.2507644E-03 | -1.1011160E-03 |
| 6 | -1 | -3.8218925E-02 | 2.8537551E-01 | -2.8537203E-01 | -6.2805221E-02 | 1.6397446E-01 | 2.0566930E-01 | 6.3625673E-02 |
| 8 | -1 | -5.7712815E-02 | -1.0765391E-01 | -7.4874280E-01 | 4.3118496E+00 | -4.5777361E+00 | -7.4881332E+00 | -1.1345463E+00 |
| 9 | -1 | -7.5748002E-03 | -1.4158027E-02 | 9.1661541E-03 | -2.1569840E-02 | 3.6163245E-02 | 7.3264262E-03 | -2.8145923E-02 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -9.8312884E-07 | -3.5385093E-07 | -9.0652028E-08 | 9.9153588E-10 | 7.5516120E-09 | 2.6342395E-09 | 1.0824083E-09 |
| 4 | -1.3065950E-03 | -8.5294701E-04 | -4.0869610E-04 | -1.3445777E-04 | -1.1284516E-05 | 1.5006498E-05 | 2.6972696E-05 |
| 5 | -3.1822305E-04 | 5.0304668E-04 | 2.4368567E-04 | 7.8153418E-05 | 1.3949125E-05 | -7.8394063E-06 | -1.2168055E-05 |
| 6 | -1.1684107E-01 | -3.0448598E-01 | -3.9783731E-01 | -2.4702817E-01 | 2.7171890E-01 | 2.7274883E-01 | 1.4407377E+00 |
| 8 | 2.9267811E+01 | 3.5866851E+01 | -4.6726185E+01 | -1.0766280E+02 | -6.1778481E+01 | 7.5616722E+01 | 2.1927111E+02 |
| 9 | -3.0895673E-02 | -1.5153357E-02 | 7.0157554E-03 | 1.9832757E-02 | 1.8655709E-02 | 9.6324716E-03 | -1.9218368E-03 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -6.9830011E-11 | -9.5540478E-11 | -2.4888725E-11 | 7.0997614E-12 |
| 4 | 1.7846476E-05 | 6.9251316E-06 | -1.3933410E-06 | -2.1769423E-06 |
| 5 | -1.2552747E-05 | -1.2849256E-05 | -1.4681535E-06 | 4.0383916E-06 |
| 6 | -4.3857964E-01 | 7.9595952E-01 | -3.1269760E+00 | 1.5520007E+00 |
| 8 | 5.7297633E+02 | 6.1766356E+01 | -2.5875138E+03 | 1.8733968E+03 |
| 9 | -1.0509032E-02 | -1.1376745E-02 | -6.2928483E-03 | 1.0611408E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.86 | mm | 0.006 | printed | lens table of Example 13 in text.md |
| f_element1 | focal length of element 1 in air |  | -8.22 | mm | 0.0658 | printed | lens table of Example 13 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.05 | mm | 0.0164 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
