# Wide-angle lens, 10 elements, 5.167 mm, f/2.73

- lens: US10156696B2/example-3
- source: US10156696B2
- example: Example 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.167
- f_number: 2.73
- half_field_deg: 47.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 10 elements and 4 aspheric surfaces. The focal length is 5.167 mm at f/2.73, with a half field
of 47.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.41735 | 2 | 1.85001 / 43 | element 1 |
| 2 | 10.39543 | 3.98 | air |  |
| 3 | -439.58513 | 2 | 1.58313 / 59.42 | element 2, asphere |
| 4 | 10.30347 | 4.009 | air | asphere |
| 5 | 38.18045 | 4.561 | 1.60372 / 37.63 | element 3 |
| 6 | -23.30187 | 0.2 | air |  |
| 7 | 205.51634 | 1 | 1.85001 / 43 | element 4 |
| 8 | 9.47986 | 1.76 | air |  |
| 9 | 15.95767 | 9.852 | 1.63098 / 34.93 | element 5 |
| 10 | -19.73383 | 5.121 | air |  |
| 11 | infinity | 2.868 | air | stop |
| 12 | 24.99431 | 4.849 | 1.52659 / 63.98 | element 6 |
| 13 | -18.0336 | 0.2 | air |  |
| 14 | 72.87679 | 1.067 | 1.76354 / 26.82 | element 7 |
| 15 | 21.37518 | 0.72 | air |  |
| 16 | infinity | 6.924 | 1.618 / 63.33 | element 8 |
| 17 | -8.48373 | 1 | 1.83382 / 24.78 | element 9 |
| 18 | -26.31185 | 0.2 | air |  |
| 19 | 19.63797 | 3.673 | 1.58313 / 59.42 | element 10, asphere |
| 20 | -30.3832 | 5 | air | asphere |
| 21 | infinity | 1 | 1.51633 / 64.14 |  |
| 22 | infinity | 5.345 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.3877788E-18 | 1.1882872E-03 | -8.3667228E-06 | -7.5629536E-05 | 2.4416316E-05 | -3.7160452E-06 | -3.3766401E-07 |
| 4 | 0 | 2.0328791E-18 | 1.6475665E-03 | -6.7643221E-04 | 2.9757977E-04 | -5.9808478E-05 | -8.6090391E-06 | 5.2460884E-06 |
| 19 | 0 | -8.6736174E-20 | -4.844635E-05 | 1.0364631E-06 | -3.5156029E-06 | 2.1969487E-06 | -3.1438406E-07 | -8.4119832E-08 |
| 20 | 0 | 8.6736174E-20 | 1.184894E-04 | -3.7148447E-05 | 8.5199118E-06 | 1.4524847E-06 | -9.0099059E-07 | 5.061453E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 2.2096642E-07 | -1.813387E-08 | -3.9433224E-09 | 6.838568E-10 | 1.9989983E-11 | -9.6486517E-12 | 2.1828433E-13 |
| 4 | -3.5856636E-07 | -1.528661E-07 | 2.495516E-08 | 1.6284966E-09 | -5.6816616E-10 | 8.2705161E-12 | 5.8585388E-12 |
| 19 | 2.681274E-08 | 8.9627549E-10 | -8.5506592E-10 | 9.0383055E-12 | 1.530737E-11 | -3.0839098E-13 | -1.6065077E-13 |
| 20 | 3.1895025E-08 | -3.7016922E-09 | -6.1325499E-10 | 8.7768311E-11 | 7.0264252E-12 | -1.0405205E-12 | -4.83204E-14 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 6.3559051E-14 | -3.0616853E-15 | -1.628724E-16 | 1.0411747E-17 |
| 4 | -3.099547E-13 | -2.1989919E-14 | 1.8009466E-15 | -1.3770112E-17 |
| 19 | 2.7239732E-15 | 9.1211405E-16 | -8.2875334E-18 | -2.1467334E-18 |
| 20 | 6.2283199E-15 | 1.8291453E-16 | -1.5010825E-17 | -2.8291027E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.167 | mm | 0.0207 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
