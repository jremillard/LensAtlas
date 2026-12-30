# Camera lens, 4 elements, 6.414 mm

- lens: US9013811B2/example-1
- source: US9013811B2
- example: Example 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.414
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus using the
same". It has 4 elements and 4 aspheric surfaces. The focal length is 6.414 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.9999 | 2.783 | 1.58913 / 61.14 | element 1 |
| 2 | 2.6452 | 1.35 | air |  |
| 3 | infinity | 0.608 | air |  |
| 4 | 12.31 | 5.032 | 1.755 / 52.32 | element 2 |
| 5 | -4.9054 | 0.55 | air |  |
| 6 | 12.9255 | 1.262 | 1.6336 / 23.59 | element 3, asphere |
| 7 | 3.0611 | 0.545 | air | asphere |
| 8 | 5.9524 | 2.65 | 1.53391 / 55.96 | element 4, asphere |
| 9 | -6.6457 | 5.7253 | air | asphere |
| 10 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 0.000002 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 1.491962855E-03 | -7.237656912E-03 | -9.941735345E-04 | 7.791150186E-06 | 1.911545861E-05 | -9.225005602E-07 | 6.230067042E-05 |
| 7 | -1 | 3.663216868E-03 | -8.818113701E-03 | -8.67738673E-04 | -5.663043788E-05 | -3.414160616E-04 | 1.507686815E-04 | 5.326874284E-05 |
| 8 | -4.1504 | 6.287614891E-03 | -2.544350849E-03 | 2.051490772E-03 | 8.469673589E-05 | 1.507536334E-04 | -8.75980669E-04 | 4.117396011E-04 |
| 9 | -6.247 | 1.034331111E-02 | -1.224801932E-02 | 4.466616499E-03 | 4.606376438E-04 | -6.732784515E-04 | 1.196045157E-04 | 0 |

| surface | A10 |
|---|---|
| 6 | -1.828585194E-05 |
| 7 | -1.831932427E-05 |
| 8 | -5.37857725E-05 |
| 9 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.4143 | mm | 0.0257 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
