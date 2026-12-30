# Zoom lens, 6 elements, 4.75 to 18.5227 mm, f/2.91857 to 6.48639

- lens: US7742235B2/example-i-1
- source: US7742235B2
- example: Example I-1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.75 to 18.5227
- f_number: 2.91857 to 6.48639
- half_field_deg: 38.9561 to 10.9246
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 6 elements and 5 aspheric surfaces. The focal length is 4.75 to 18.5227 mm at f/2.91857 to
6.48639, with a half field of 38.9561 to 10.9246 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 4.75 | 2.91857 | 38.9561 | 14.3395 | 2.7747 | 4.5786 | 0.902319 |
| 2 | 8.7822 | 3.97166 | 22.6993 | 6.3773 | 9.0286 | 3.5406 | 0.870725 |
| 3 | 18.5227 | 6.48639 | 10.9246 | 1.356 | 20.7698 | 1.1596 | 0.904224 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.21619 | 1 | 1.9 / 34.5 | element 1 |
| 2 | 5.35925 | 1.7791 | air | asphere |
| 3 | 9.20486 | 1.6 | 2.14 / 17 | element 2, asphere |
| 4 | 15.16452 | d4 | air |  |
| 5 | infinity | 0.35 | air | stop |
| 6 | 4.66268 | 2.5 | 1.80359 / 40.8 | element 3, asphere |
| 7 | -20.84682 | 0.4 | 1.80518 / 25.5 | element 4 |
| 8 | 4.11385 | 0.4769 | air |  |
| 9 | 16.49094 | 1.1441 | 1.7725 / 49.6 | element 5 |
| 10 | -16.49094 | d10 | air |  |
| 11 | 34.991 | 1.52 | 1.66547 / 55.2 | element 6, asphere |
| 12 | -20.15402 | d12 | air | asphere |
| 13 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.63292 | 1.0579E-03 | -5.83521E-06 | -1.81866E-07 | 2.11526E-08 | -8.10532E-10 | 1.45996E-11 |
| 3 | 0 | 1.02754E-04 | -1.002E-06 | -1.5413E-07 | 6.70062E-09 | -8.38648E-11 | 1.34371E-12 |
| 6 | -0.200586 | -2.90849E-04 | -4.77571E-06 | 1.92564E-07 | -4.44167E-08 | 0 | 0 |
| 11 | 0 | -2.95645E-04 | -1.10027E-05 | -1.41491E-06 | 0 | 0 | 0 |
| 12 | 0 | -6.95283E-05 | -2.54335E-05 | -5.33846E-07 | -2.96027E-08 | 9.51855E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.75 | mm | 0.019 | printed | lens table of Example I-1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.90234 | mm | 0.006 | printed | lens table of Example I-1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.956 deg, position 1 | 3.6 | mm | 0.072 | printed | lens table of Example I-1 in text.md |
| f_2 | focal length | position 2 | 8.7822 | mm | 0.0351 | printed | lens table of Example I-1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87076 | mm | 0.006 | printed | lens table of Example I-1 in text.md |
| f_3 | focal length | position 3 | 18.5227 | mm | 0.0741 | printed | lens table of Example I-1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.90433 | mm | 0.00926 | printed | lens table of Example I-1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
