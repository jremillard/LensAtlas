# Miniature camera lens, 5 elements, 4.439 mm, f/2.9

- lens: US9279957B2/example-7
- source: US9279957B2
- example: Example 7, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.439
- f_number: 2.9
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 4.439
mm at f/2.9, with a half field of 36.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.9 (focal length divided by entrance pupil diameter).
- Half field: 36.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.57461 | 0.603 | 1.53410 / 55.80 | element 1, asphere |
| 3 | 47.79241 | 0.188 | air | asphere |
| 4 | -7.12102 | 0.348 | 1.63370 / 24.10 | element 2, asphere |
| 5 | 19.52526 | 0.343 | air | asphere |
| 6 | -6.42339 | 0.383 | 1.53372 / 55.82 | element 3, asphere |
| 7 | -8.05667 | 0.48 | air | asphere |
| 8 | 25.81378 | 0.403 | 1.63164 / 21.50 | element 4, asphere |
| 9 | 47.55690 | 0.157 | air | asphere |
| 10 | 3.09120 | 0.967 | 1.53390 / 55.95 | element 5, asphere |
| 11 | 1.73973 | 0.487 | air | asphere |
| 12 | infinity | 0.145 | 1.51633 / 64.14 | filter or cover glass |
| 13 | infinity | 0.469 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -21.107696 | -2.2661782E-02 | -5.43999E-01 | 2.321791E+01 | -1.8438211E+02 | 7.5279492E+02 | -1.6572634E+03 | 1.4239324E+03 | 1.6368217E+03 | -4.8119636E+03 | 1.9492888E+03 | 5.9156569E+03 | -9.4334918E+03 | 5.6780045E+03 | -1.2922192E+03 |
| 3 | -45.35739 | -2.5497459E-03 | -1.95834E-01 | 1.407334E+00 | -5.4400771E+00 | 3.0578468E+00 | 4.6535099E+01 | -1.7723702E+02 | 2.8157926E+02 | -1.4995313E+02 | -1.709636E+02 | 3.3733896E+02 | -2.3138028E+02 | 7.6916678E+01 | -1.1947535E+01 |
| 4 | -10.0798016 | 1.0956079E-02 | -5.3381786E-02 | 4.9837678E-01 | -2.207469E+00 | 6.1772685E+00 | -1.0198525E+01 | 8.5190124E+00 | -2.4989492E+00 | 5.6335613E+00 | -2.2539556E+01 | 4.046979E+01 | -4.7487679E+01 | 3.5627556E+01 | -1.2004892E+01 |
| 5 | -70.68363 | -7.4427956E-03 | -2.9622375E-03 | 9.9809263E-01 | -4.2153635E+00 | 6.4279893E+00 | 6.9983127E+00 | -3.147877E+01 | 8.8335446E+00 | 7.3148008E+01 | -8.6353096E+01 | -2.3435645E+01 | 9.8594183E+01 | -6.0445865E+01 | 1.1081962E+01 |
| 6 | -24.338456 | 1.4097596E-02 | -2.4009851E-02 | -1.0521517E+00 | 1.6716424E+00 | 9.2198343E+00 | -4.9079113E+01 | 9.2056443E+01 | -6.3240981E+01 | -1.4591993E+01 | -3.2390099E-01 | 9.5463391E+01 | -1.0609281E+02 | 3.7057311E+01 | -1.2057907E+00 |
| 7 | -8.8920388 | 1.3735682E-02 | 5.5837573E-01 | -6.082737E+00 | 2.4539937E+01 | -5.6459991E+01 | 7.6904242E+01 | -5.7529617E+01 | 9.683807E+00 | 3.0016274E+01 | -4.5233308E+01 | 4.0168803E+01 | -2.3662403E+01 | 8.1846925E+00 | -1.2338297E+00 |
| 8 | -9.3236335 | 2.2299801E-03 | 1.4226945E+00 | -9.4489784E+00 | 3.3378436E+01 | -6.9274235E+01 | 8.4867452E+01 | -5.5326384E+01 | 6.6669423E+00 | 1.6593071E+01 | -1.0343985E+01 | -3.363972E-03 | 2.2549613E+00 | -8.9330563E-01 | 1.1484978E-01 |
| 9 | 9e-06 | -8.6603973E-03 | 1.1455767E+00 | -4.5122894E+00 | 9.0734474E+00 | -1.0331082E+01 | 5.7768697E+00 | -1.6138063E-01 | -1.5637188E+00 | 5.474523E-01 | 2.2413434E-01 | -2.0658978E-01 | 5.356653E-02 | -4.3764378E-03 | -1.327869E-04 |
| 10 | -8.4372006 | 4.6403018E-04 | 4.2832804E-01 | -2.3674084E+00 | 4.2680533E+00 | -4.1767785E+00 | 2.3361604E+00 | -7.5848276E-01 | 3.1869381E-01 | -3.31072E-01 | 2.4702924E-01 | -1.0721095E-01 | 2.7567808E-02 | -3.9621449E-03 | 2.4712851E-04 |
| 11 | -6.5796708 | 6.4774038E-03 | 1.8274058E-01 | -1.1766013E+00 | 2.3152449E+00 | -2.3303741E+00 | 1.0976932E+00 | 6.3266721E-02 | -3.3465302E-01 | 1.2662733E-01 | 1.9333441E-02 | -3.0221675E-02 | 1.0307763E-02 | -1.6132445E-03 | 1.0023928E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.439 | mm | 0.0274 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
