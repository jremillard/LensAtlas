# Miniature camera lens, 5 elements, 3.53 mm, f/2

- lens: US8542448B2/table-15
- source: US8542448B2
- example: Table 15, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.53
- f_number: 2
- half_field_deg: 38.312
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens, imaging apparatus and
portable terminal device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.53 mm
at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.312 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.09 | air | stop |
| 2 | 2.2947 | 0.5789 | 1.53339 / 55.9 | element 1, asphere |
| 3 | -6.9045 | 0.1 | air | asphere |
| 4 | 7.3628 | 0.4 | 1.63351 / 23.6 | element 2, asphere |
| 5 | 2.0143 | 0.3224 | air | asphere |
| 6 | 3.4106 | 0.4701 | 1.53339 / 55.9 | element 3, asphere |
| 7 | 6.2565 | 0.4731 | air | asphere |
| 8 | -6.7626 | 0.7385 | 1.53339 / 55.9 | element 4, asphere |
| 9 | -1.1131 | 0.1 | air | asphere |
| 10 | 1.4164 | 0.401 | 1.53339 / 55.9 | element 5, asphere |
| 11 | 0.6084 | 0.6 | air | asphere |
| 12 | infinity | 0.145 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.4485 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.7767865 | -2.4416632E-02 | 1.4819985E-01 | -7.0869942E-01 | 9.6978791E-01 | 4.5378014E-01 | -3.0401584E+00 | 3.2907514E+00 |
| 3 | 0 | 4.2259936E-02 | -4.5590664E-01 | 1.1424874E+00 | -1.9195059E+00 | 2.6129863E+00 | -2.8010698E+00 | 1.7586789E+00 |
| 4 | 0 | 4.8640823E-02 | -5.2372723E-01 | 1.1964125E+00 | -2.0659644E+00 | 3.6122435E+00 | -4.4636475E+00 | 2.8853499E+00 |
| 5 | 0.33201597 | 4.1620049E-02 | -4.2317888E-01 | 6.7134825E-01 | -6.2882988E-01 | 7.4636505E-01 | -8.4681472E-01 | 4.9943061E-01 |
| 6 | -16.228059 | -2.1694421E-02 | 3.3506855E-02 | -4.1476716E-01 | 4.6651331E-01 | 4.2448317E-01 | -1.2744424E+00 | 9.8863773E-01 |
| 7 | -195.41364 | -3.4636732E-02 | 2.2437631E-01 | -5.963087E-01 | 3.5378419E-01 | 3.1216621E-01 | -5.5526237E-01 | 2.7948051E-01 |
| 8 | 15.225957 | -6.2595305E-02 | 4.0473408E-01 | -7.1500493E-01 | 3.9175344E-01 | 1.0380391E-01 | -2.6330992E-01 | 1.5618964E-01 |
| 9 | -10.933329 | -3.5675108E-01 | 2.8223257E-01 | -2.9135928E-02 | -1.1178005E-01 | -9.9943738E-03 | 7.2134926E-02 | -1.7382724E-02 |
| 10 | -5.7980917 | -2.0897724E-01 | -8.7158858E-02 | 1.044119E-01 | -1.8989809E-02 | 1.1241069E-02 | -1.1319415E-02 | 3.7447363E-03 |
| 11 | -3.7745367 | 2.7128062E-02 | -3.0219734E-01 | 2.658747E-01 | -4.6243798E-02 | -6.5120647E-02 | 4.595456E-02 | -1.2109069E-02 |

| surface | A10 |
|---|---|
| 2 | -1.2077217E+00 |
| 3 | -4.6641827E-01 |
| 4 | -7.1994537E-01 |
| 5 | -1.0846272E-01 |
| 6 | -2.6570121E-01 |
| 7 | -4.8961164E-02 |
| 8 | -3.9074913E-02 |
| 9 | -2.3404937E-03 |
| 10 | -4.1018767E-04 |
| 11 | 1.1851884E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.53 | mm | 0.0141 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.3 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.51 | mm | 0.0361 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.29 | mm | 0.106 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.39 | mm | 0.0191 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants,
  aspheric terms.
- Field: the plots of the patent are labelled up to this angle.
