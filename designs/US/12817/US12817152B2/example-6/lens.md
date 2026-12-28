# Camera lens, 10 elements, 48.831 mm, f/3.6

- lens: US12817152B2/example-6
- source: US12817152B2
- example: Example 6, TABLE-US-00016 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.831
- f_number: 3.6
- half_field_deg: 28.52
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 4 aspheric surfaces. The focal length is 48.831 mm at f/3.6, with a half field of
28.52 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.52 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.95485 | 1.01 | 1.80809 / 22.76 | element 1 |
| 2 | 11.59724 | 3.316 | 1.883 / 39.22 | element 2 |
| 3 | 31.69347 | 1.5 | air |  |
| 4 | infinity | 2.114 | air | stop |
| 5 | -1678.73867 | 1.065 | 1.801 / 34.97 | element 3 |
| 6 | 9.62524 | 4.292 | 1.497 / 81.54 | element 4 |
| 7 | -126.61997 | 0.5 | air |  |
| 8 | 34.13778 | 2.983 | 1.95375 / 32.32 | element 5 |
| 9 | -283.4926 | 1.182 | 1.51633 / 64.14 | element 6 |
| 10 | 30.96218 | 7.723 | air |  |
| 11 | -10.88117 | 1.661 | 1.51633 / 64.06 | element 7, asphere |
| 12 | -17.92363 | 1.131 | air | asphere |
| 13 | 897.87364 | 3.319 | 1.7305 / 53.94 | element 8, asphere |
| 14 | -75.71851 | 2.37 | air | asphere |
| 15 | -33.3435 | 1.204 | 1.51742 / 52.15 | element 9 |
| 16 | -125.09035 | 0.5 | air |  |
| 17 | -16225.4296 | 3.969 | 2.001 / 29.13 | element 10 |
| 18 | -115.23079 | 10.142 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0 | -1.3994655E-04 | 4.6533138E-05 | -3.9047817E-06 | -1.3418143E-07 | 2.8957951E-08 | 2.4140054E-09 | -8.4851446E-11 |
| 12 | 0 | -8.7563548E-05 | 2.571845E-05 | -1.7826894E-06 | -3.8665031E-08 | 7.5564155E-09 | 3.5648402E-10 | -3.8389741E-11 |
| 13 | 0 | -5.3730347E-06 | -7.7178139E-07 | -4.6842481E-08 | 2.7222574E-09 | 2.8254611E-11 | 3.72879E-12 | 2.3855341E-13 |
| 14 | 0 | -8.6223667E-06 | -3.9311737E-07 | -3.2060723E-08 | -7.3803224E-10 | -7.433638E-12 | 1.4370809E-12 | 1.5291656E-13 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 11 | -2.4597299E-11 | -2.1919797E-12 | 1.3156984E-13 | 1.52098E-14 | 1.0550449E-15 | 3.0459991E-17 | 3.9533613E-18 |
| 12 | 7.3001544E-13 | -1.5562517E-13 | -5.0512171E-15 | 9.5103582E-16 | 1.3470143E-16 | 5.7117142E-18 | -4.6211786E-19 |
| 13 | 9.190375E-15 | 3.0004441E-16 | 2.3698342E-18 | -2.4466923E-18 | -1.4234212E-19 | -4.0260751E-21 | 7.2994597E-23 |
| 14 | -5.4837675E-15 | -1.8630509E-16 | 1.1850329E-17 | 1.7396894E-18 | 2.0147564E-19 | 9.9236976E-21 | 6.0959484E-23 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 11 | -6.6866907E-19 | -2.8278068E-19 | 2.5393701E-20 |
| 12 | -8.9956948E-20 | -5.479273E-21 | 6.79237E-22 |
| 13 | 8.3490061E-24 | 1.3096628E-24 | -9.1176197E-26 |
| 14 | -1.0247438E-23 | -1.4535104E-24 | -1.2744508E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.831 | mm | 0.195 | printed | TABLE-US-00016 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 10.142 | mm | 0.0406 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
