# Miniature camera lens, 5 elements, 3.89 mm, f/2.39

- lens: US9529177B2/example-2
- source: US9529177B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.89
- f_number: 2.39
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.89 mm at f/2.39, with a half field of 38.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.39 (focal length divided by entrance pupil diameter).
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | 2.2066 | 0.6481 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -2.9267 | 0.0996 | air | asphere |
| 4 | -3.9204 | 0.258 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 400.3962 | 0.6326 | air | asphere |
| 6 | -0.9879 | 0.4158 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -0.7465 | 0.1145 | air | asphere |
| 8 | -400.3603 | 0.5227 | 1.63351 / 23.63 | element 4, asphere |
| 9 | 4.3891 | 0.3398 | air | asphere |
| 10 | -3.6264 | 0.55 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 7.4036 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.51680 / 64.20 | filter or cover glass |
| 13 | infinity | 0.4227 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.05833702 | 6.7728011E-02 | -1.1924064E+00 | 3.3538051E+00 | 3.1252559E+00 | -4.4461249E+01 | 1.1932749E+02 | -1.5639909E+02 | 1.0397295E+02 | -2.8152748E+01 |
| 3 | -9.9683351 | -1.4262294E-01 | 1.5859261E-01 | -2.6486639E+00 | 1.309513E+01 | -3.4791929E+01 | 5.4145477E+01 | -4.9731362E+01 | 2.5199275E+01 | -5.5080569E+00 |
| 4 | 11.491128 | -7.3353333E-02 | 1.5273929E+00 | -2.6829713E+00 | -5.678912E+00 | 3.3811153E+01 | -6.7920503E+01 | 7.2086228E+01 | -3.9926134E+01 | 9.0584398E+00 |
| 5 | -11.000009 | 1.7629306E-01 | 4.5833825E-01 | -1.8713456E+00 | 5.3387048E+00 | -1.2492119E+01 | 2.0599903E+01 | -2.1639648E+01 | 1.2983465E+01 | -3.3490428E+00 |
| 6 | -1.60216677 | -2.3146859E-01 | 2.0546312E+00 | -8.414057E+00 | 2.5504013E+01 | -5.3220552E+01 | 7.3436554E+01 | -6.2874972E+01 | 2.9938998E+01 | -6.0333231E+00 |
| 7 | -4.6129815 | -1.0722291E+00 | 2.2559092E+00 | -2.0209435E+00 | 1.4665871E+00 | -4.2523862E+00 | 1.0190754E+01 | -1.1481348E+01 | 6.1400542E+00 | -1.2799898E+00 |
| 8 | 9 | -9.7215398E-02 | 2.079417E+00 | -9.7204062E+00 | 2.2180122E+01 | -2.9946842E+01 | 2.515535E+01 | -1.2919475E+01 | 3.7012619E+00 | -4.5135214E-01 |
| 9 | -2.4956909 | -3.3467284E-01 | 3.0684809E-01 | -1.4952634E-01 | 2.3593894E-01 | -3.306581E-01 | 2.2115426E-01 | -6.7496931E-02 | 2.6327363E-03 | 2.3401424E-03 |
| 10 | -2.949862 | 9.4319987E-02 | -2.8588467E-01 | 7.707408E-01 | -1.5423801E+00 | 1.8692291E+00 | -1.3752078E+00 | 6.1009383E-01 | -1.5076183E-01 | 1.5957035E-02 |
| 11 | 1.9375442 | 1.3476585E-02 | -1.0217624E-02 | 5.0978785E-02 | -2.5906706E-01 | 3.8554666E-01 | -2.8375561E-01 | 1.1478965E-01 | -2.4436764E-02 | 2.1344309E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.89 | mm | 0.0156 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
