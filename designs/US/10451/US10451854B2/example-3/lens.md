# Projection lens with an image inside, 21 elements, 1 mm, f/2.02

- lens: US10451854B2/example-3
- source: US10451854B2
- example: Example 3, in text.md
- type: projection lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.02
- half_field_deg: 66.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection-type display apparatus, and imaging apparatus". It has 21 elements with 6 aspheric
surfaces. The focal length is 1 mm at f/2.02, with a half field of 66.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 33.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.0518 | 0.7831 | 1.53158 / 55.08 | asphere |
| 2 | 53.4324 | 1.1069 | air | asphere |
| 3 | 12.6834 | 0.5338 | 1.8061 / 40.93 |  |
| 4 | 6.2958 | 1.7177 | air |  |
| 5 | 12.6433 | 0.3952 | 1.90366 / 31.31 |  |
| 6 | 4.6057 | 2.7478 | air |  |
| 7 | -14.5435 | 0.2952 | 1.6779 / 55.34 |  |
| 8 | 6.9377 | 0.4782 | air |  |
| 9 | 10.8264 | 0.744 | 1.491 / 57.58 | asphere |
| 10 | 7.9159 | 7.9154 | air | asphere |
| 11 | -59.819 | 0.8796 | 1.7495 / 35.33 |  |
| 12 | -11.3463 | 0.0059 | air |  |
| 13 | 14.6852 | 0.8649 | 1.5927 / 35.31 |  |
| 14 | 3713.1129 | 8.2657 | air |  |
| 15 | 12.1496 | 1.8251 | 1.437 / 95.10 |  |
| 16 | -13.3582 | 0.0057 | air |  |
| 17 | 21.0529 | 1.8939 | 1.58913 / 61.13 |  |
| 18 | -7.6748 | 0.3216 | 1.80518 / 25.46 |  |
| 19 | 4.9616 | 3.2363 | 1.497 / 81.61 |  |
| 20 | -14.2869 | 5.453 | air |  |
| 21 | -5.1198 | 0.7831 | 1.491 / 57.58 | asphere |
| 22 | -3.9989 | 0.0588 | air | asphere |
| 23 | 16.5109 | 0.9123 | 1.80518 / 25.46 |  |
| 24 | -438.7278 | 9.1534 | air |  |
| 25 | -42.0849 | 1.3042 | 1.80518 / 25.46 |  |
| 26 | -12.0276 | 17.981 | air |  |
| 27 | 69.118 | 0.3194 | 1.8061 / 33.27 |  |
| 28 | 14.8391 | 0.8354 | air |  |
| 29 | -21.7078 | 0.6251 | 1.834 / 37.16 |  |
| 30 | -11.2383 | 0.0061 | air |  |
| 31 | 8.9655 | 1.4198 | 1.59282 / 68.62 |  |
| 32 | -48.8451 | 5.8986 | air |  |
| 33 | infinity | 3.2114 | air | stop |
| 34 | -5.8492 | 0.2107 | 1.76182 / 26.52 |  |
| 35 | 5.6919 | 1.274 | 1.497 / 81.61 |  |
| 36 | -7.2868 | 0.006 | air |  |
| 37 | 16.8975 | 0.7524 | 1.497 / 81.61 |  |
| 38 | -15.1218 | 2.9368 | air |  |
| 39 | 348.0084 | 1.0801 | 1.89286 / 20.36 |  |
| 40 | -8.9629 | 3.524 | air |  |
| 41 | infinity | 4.8944 | 1.51633 / 64.14 | plane plate |
| 42 | infinity | 0.0035 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -5.39711147 | 9.16864511E-04 | 2.89267772E-03 | -8.57307839E-04 | 1.15264488E-04 | 2.99723532E-06 | -2.93892374E-06 | 1.89600851E-07 | 3.44500426E-08 | -4.4336097E-09 | -1.12309223E-10 | 3.68181577E-11 | -7.5632237E-13 | -1.07547454E-13 | 4.58085614E-15 |
| 2 | -16 | 1.48771351E-02 | -2.11071797E-02 | 2.15663281E-02 | -1.53387516E-02 | 7.6326341E-03 | -2.69579949E-03 | 6.89533898E-04 | -1.29321776E-04 | 1.78022732E-05 | -1.77775823E-06 | 1.25235136E-07 | -5.89622716E-09 | 1.663979E-10 | -2.12773172E-12 |
| 9 | 0 | 0 | 6.00058789E-03 | 5.30088598E-04 | -7.24081696E-04 | 9.19747598E-05 | -2.33271162E-07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | 5.92633033E-03 | -2.49331153E-04 | -3.74512253E-04 | 1.37538719E-05 | 6.96954755E-06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 21 | -3.43915809 | -1.4798734E-02 | 2.15652811E-02 | -2.98423037E-03 | -9.12331226E-03 | 7.79897004E-03 | -2.81417434E-03 | 4.17091589E-04 | 2.17570413E-05 | -1.1941823E-05 | -1.00462643E-06 | 7.70262851E-07 | -1.17430488E-07 | 8.10744381E-09 | -2.47060724E-10 |
| 22 | -2.109131 | -1.73680892E-02 | 3.01885404E-02 | -1.20836426E-02 | 2.15123108E-03 | 7.55845488E-05 | 2.64939899E-05 | -5.56610656E-05 | 8.9387883E-06 | 1.49549569E-06 | -2.4840189E-07 | -6.48408467E-08 | 5.02009387E-09 | 2.32563982E-09 | -2.5401706E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent places flat mirrors ("optical path bending means") between two of the lens groups. They
  are left out here; the two distances before and behind each mirror are added.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
