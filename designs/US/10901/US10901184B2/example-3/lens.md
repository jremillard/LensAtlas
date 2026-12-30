# Miniature camera lens, 6 elements, 5.2 mm, f/2.47

- lens: US10901184B2/example-3
- source: US10901184B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.2
- f_number: 2.47
- half_field_deg: 26.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 6 elements and 12 aspheric surfaces. The focal length is 5.2 mm at f/2.47, with a
half field of 26.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2.47 (focal length divided by entrance pupil diameter).
- Half field: 26.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4336 | 0.6856 | 1.546 / 56.114 | element 1, asphere |
| 2 | 11.2062 | 0.1269 | air | asphere |
| 3 | -33.4236 | 0.2325 | 1.667 / 20.353 | element 2, asphere |
| 4 | 5.3309 | 0.2153 | air | asphere |
| 5 | 4.8308 | 0.2377 | 1.644 / 23.517 | element 3, asphere |
| 6 | 3.0348 | 0.4445 | air | asphere |
| 7 | 10.3957 | 0.3725 | 1.644 / 23.517 | element 4, asphere |
| 8 | -28.6398 | 0.4995 | air | asphere |
| 9 | -2.7135 | 0.35 | 1.546 / 56.114 | element 5, asphere |
| 10 | -2.5699 | 0.4115 | air | asphere |
| 11 | 14.3889 | 0.4 | 1.536 / 55.650 | element 6, asphere |
| 12 | 2.2773 | 0.63 | air | asphere |
| 13 | infinity | 0.21 | 1.518 / 64.197 | filter or cover glass |
| 14 | infinity | 0.2908 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.778146 | 3.4307E-02 | -4.493E-03 | 1.05082E-01 | -3.65244E-01 | 7.24763E-01 | -8.03614E-01 | 4.70809E-01 | -1.14982E-01 | 0 |
| 2 | 0.231531 | -5.289E-03 | -4.4471E-02 | 3.06088E-01 | -9.05257E-01 | 1.604151E+00 | -1.620327E+00 | 8.48014E-01 | -1.84693E-01 | 0 |
| 3 | 0.1 | 2.5E-02 | 2.5E-02 | 2.4755E-02 | 2.5E-02 | 1.886E-03 | -2.5E-02 | -2.5E-02 | 1.5458E-02 | 0 |
| 4 | 0.1 | 1.4955E-02 | 4.5E-02 | 4.5E-02 | 4.5E-02 | 4.5E-02 | 3.508E-02 | -9.57E-03 | -6.9984E-02 | 0 |
| 5 | 1.056224 | -1.94002E-01 | 6.183E-03 | 3.30325E-01 | -8.16773E-01 | 2.017686E+00 | -2.874559E+00 | 2.13212E+00 | -7.09461E-01 | 0 |
| 6 | -0.807369 | -1.56432E-01 | 2.1831E-02 | 3.64204E-01 | -5.45066E-01 | 4.12711E-01 | 3.66643E-01 | -9.50634E-01 | 4.6364E-01 | 0 |
| 7 | -0.3275 | -1.05461E-01 | -7.7993E-02 | 2.30192E-01 | -3.35702E-01 | 6.50596E-01 | -7.28282E-01 | 3.76863E-01 | -7.3753E-02 | 0 |
| 8 | 0.868247 | -1.03005E-01 | -1.05168E-01 | 2.96703E-01 | -5.12904E-01 | 7.82773E-01 | -6.77921E-01 | 2.85563E-01 | -4.6291E-02 | 0 |
| 9 | -7.862036 | -1.6801E-02 | -2.69163E-01 | 3.12986E-01 | -2.35249E-01 | 2.89946E-01 | -2.68626E-01 | 1.0964E-01 | -1.5173E-02 | 0 |
| 10 | -7.226317 | 4.7921E-02 | -1.20835E-01 | 1.9549E-02 | 1.75814E-01 | -1.97408E-01 | 9.2301E-02 | -2.0451E-02 | 1.764E-03 | 0 |
| 11 | 16.029987 | -1.91682E-01 | 1.20853E-01 | -6.3008E-02 | 3.3712E-02 | -1.4344E-02 | 3.895E-03 | -5.75E-04 | 3.5E-05 | 0 |
| 12 | 0.059056 | -2.85858E-01 | 2.18788E-01 | -1.6768E-01 | 9.9816E-02 | -4.3004E-02 | 1.2674E-02 | -2.409E-03 | 2.65E-04 | -1.3E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.2 | mm | 0.0208 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
