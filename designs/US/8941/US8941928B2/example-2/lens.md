# Miniature camera lens, 6 elements, 4.464 mm, f/2.43

- lens: US8941928B2/example-2
- source: US8941928B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.464
- f_number: 2.43
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
4.464 mm at f/2.43, with a half field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.43 (focal length divided by entrance pupil diameter).
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.169 | air | stop |
| 2 | 1.8779 | 0.65 | 1.53391 / 55.89 | element 1, asphere |
| 3 | 16.7496 | 0.1 | air | asphere |
| 4 | 5.1228 | 0.35 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.2273 | 0.291 | air | asphere |
| 6 | 4.9917 | 0.552 | 1.53391 / 55.89 | element 3, asphere |
| 7 | 67.8269 | 0.404 | air | asphere |
| 8 | -6.6614 | 0.86 | 1.53391 / 55.89 | element 4, asphere |
| 9 | -1.3436 | 0.108 | air | asphere |
| 10 | -2.0897 | 0.459 | 1.63351 / 23.63 | element 5, asphere |
| 11 | -3.6142 | 0.242 | air | asphere |
| 12 | -65.3422 | 0.614 | 1.53391 / 55.89 | element 6, asphere |
| 13 | 1.5538 | 0.7 | air | asphere |
| 14 | infinity | 0.11 | 1.51633 / 64.14 | filter or cover glass |
| 15 | infinity | 0.084 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.4860443 | -5.228226E-02 | 2.272512E-01 | -4.488526E-01 | 5.194808E-01 | -3.162373E-01 | 1.247383E-01 | -6.610419E-02 | 3.052971E-02 |
| 3 | 0 | -1.759574E-03 | -2.830239E-02 | 6.295776E-02 | -9.00561E-03 | -1.907486E-02 | -5.204214E-03 | 9.972907E-03 | -1.950937E-03 |
| 4 | -5.915803 | 3.411811E-02 | -2.889386E-01 | 6.537888E-01 | -9.704512E-01 | 9.610967E-01 | -6.106226E-01 | 2.136715E-01 | -3.794279E-02 |
| 5 | -20.85191 | 5.527058E-02 | -8.075274E-02 | 5.598232E-01 | -1.226838E+00 | 1.351893E+00 | -7.849332E-01 | 2.099441E-01 | -1.486701E-02 |
| 6 | 1.598139 | 3.114726E-02 | -9.699387E-02 | -8.037441E-02 | 5.384692E-01 | -8.074963E-01 | 5.306347E-01 | -1.245342E-01 | 4.126426E-05 |
| 7 | 0 | -1.893655E-01 | 9.133743E-01 | -2.685346E+00 | 4.783731E+00 | -5.591039E+00 | 4.235805E+00 | -1.920355E+00 | 3.993472E-01 |
| 8 | 5.794719 | -1.683145E-02 | 3.377313E-02 | 5.772894E-02 | -3.292496E-01 | 4.147531E-01 | -2.177597E-01 | 3.010953E-02 | 3.864735E-03 |
| 9 | -11.94277 | 2.843494E-01 | -3.934877E-01 | -8.21097E-02 | 2.839862E-01 | -1.30496E-01 | 4.672722E-02 | -2.304395E-02 | 4.803991E-03 |
| 10 | -38.16815 | 3.296948E-01 | -2.103225E-01 | -2.340913E-01 | 1.302677E-01 | 5.757226E-02 | -3.104894E-02 | -4.373892E-03 | 2.417269E-03 |
| 11 | -51.00001 | 2.004386E-01 | -1.219345E-01 | -1.251501E-01 | 5.844234E-02 | 2.517882E-02 | -1.055096E-02 | -1.583451E-03 | 6.39432E-04 |
| 12 | 0 | 1.674636E-01 | -4.903304E-01 | 2.686648E-01 | -4.285135E-03 | -4.452678E-02 | 2.141531E-02 | -5.26318E-03 | 5.601866E-04 |
| 13 | -7.18548 | 5.691795E-02 | -2.606303E-01 | 2.277898E-01 | -8.013343E-02 | 1.036812E-03 | 8.095976E-03 | -2.44508E-03 | 2.400271E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.464 | mm | 0.0179 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
