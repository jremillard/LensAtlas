# Miniature camera lens, 5 elements, 3.92 mm, f/2.4

- lens: US9529177B2/example-4
- source: US9529177B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.92
- f_number: 2.4
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.92 mm at f/2.4, with a half field of 37.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0912 | air | stop |
| 2 | 2.0719 | 0.7066 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -2.7692 | 0.1152 | air | asphere |
| 4 | -3.9616 | 0.2536 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 55.4024 | 0.4744 | air | asphere |
| 6 | -1.4890 | 0.65 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -0.8810 | 0.1321 | air | asphere |
| 8 | -3.1607 | 0.55 | 1.63351 / 23.63 | element 4, asphere |
| 9 | -35.0067 | 0.4131 | air | asphere |
| 10 | -2.7120 | 0.3908 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 6.4352 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.51680 / 64.20 | filter or cover glass |
| 13 | infinity | 0.3012 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.3256719 | 9.9124578E-03 | -5.8404949E-01 | 1.7769797E+00 | -2.6400193E+00 | 7.3580707E-01 | 2.1091211E+00 | -2.3664605E+00 | 7.0663932E-01 | -4.5347787E-02 |
| 3 | -4.9053459 | -7.5717832E-02 | -3.2105028E-01 | 9.1489087E-01 | -1.457562E+00 | -4.806196E-01 | 4.7426552E+00 | -6.211841E+00 | 3.414857E+00 | -7.231489E-01 |
| 4 | 11.649385 | -3.6344584E-02 | 1.7870334E+00 | -5.8760299E+00 | 8.8465748E+00 | -6.154722E+00 | -3.0428948E-01 | 4.5381376E+00 | -3.5008754E+00 | 8.8952159E-01 |
| 5 | -11.000009 | 1.4345379E-01 | 1.1705076E+00 | -5.2641355E+00 | 1.2664993E+01 | -1.9411142E+01 | 1.8985634E+01 | -1.1403541E+01 | 4.096321E+00 | -7.6611785E-01 |
| 6 | -1.42123804 | -1.2603436E-01 | 1.0866521E+00 | -2.3051618E+00 | 2.971757E+00 | -2.2364469E+00 | 8.0153599E-01 | 6.3909731E-02 | -1.2072863E-01 | 4.6889356E-03 |
| 7 | -5.4800336 | -7.8924749E-01 | 2.2349144E+00 | -3.1571499E+00 | 2.8237182E+00 | -1.4196678E+00 | 6.7721117E-02 | 4.4627562E-01 | -2.577539E-01 | 3.837213E-02 |
| 8 | 1.5088378 | 2.2956737E-01 | -1.7153483E-01 | 5.2378229E-02 | -2.9391561E-01 | 4.3668994E-01 | -2.1877403E-01 | 2.0449915E-02 | 7.5227574E-03 | -1.0202783E-03 |
| 9 | -7.2504606 | -2.0935998E-01 | -5.9273396E-02 | 8.0142551E-01 | -1.1476997E+00 | 7.0536763E-01 | -1.1846172E-01 | -7.9126616E-02 | 3.8433951E-02 | -4.12455E-03 |
| 10 | -3.2402741 | -4.099701E-03 | -1.1382559E-01 | 1.5314789E-01 | -3.6470848E-02 | -4.4826835E-02 | 2.8455702E-02 | -3.5427034E-03 | -4.1434218E-04 | -2.1412682E-05 |
| 11 | 4.4252416 | 2.9774264E-02 | -1.2896055E-01 | 1.1727498E-01 | -4.7066597E-02 | 2.954864E-03 | 3.8116928E-03 | -1.3104277E-03 | 2.8701374E-04 | -5.0810402E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.92 | mm | 0.0157 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
