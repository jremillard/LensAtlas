# Miniature camera lens, 6 elements, 5.22 mm, f/2.05

- lens: US9323029B2/example-2
- source: US9323029B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.22
- f_number: 2.05
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
5.22 mm at f/2.05, with a half field of 36.1 degrees.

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
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16227 | air | stop |
| 2 | 2.30002 | 0.76823 | 1.54488 / 54.867 | element 1, asphere |
| 3 | -36.5213 | 0.05302 | air | asphere |
| 4 | 5.45991 | 0.25695 | 1.6335 / 23.618 | element 2, asphere |
| 5 | 2.56789 | 0.64716 | air | asphere |
| 6 | 16.72423 | 0.4853 | 1.54488 / 54.867 | element 3, asphere |
| 7 | 25.10519 | 0.32069 | air | asphere |
| 8 | 28.76657 | 0.36366 | 1.54488 / 54.867 | element 4, asphere |
| 9 | -2.6404 | 0.094 | air | asphere |
| 10 | -1.75015 | 0.4934 | 1.6335 / 23.618 | element 5, asphere |
| 11 | -2.07249 | 0.60613 | air | asphere |
| 12 | 24.99252 | 0.84431 | 1.54488 / 54.867 | element 6, asphere |
| 13 | 1.8605 | 0.5193 | air | asphere |
| 14 | infinity | 0.27263 | 1.51633 / 64.141 |  |
| 15 | infinity | 0.47056 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.3095166 | -1.2447951E-02 | 8.5352142E-03 | 3.3629354E-03 | -1.5138527E-01 | 6.5026793E-01 | -1.2562453E+00 | 1.1218439E+00 |
| 3 | 8.0720329 | -1.5362517E-01 | 4.6625214E-01 | -2.4999412E+00 | 8.652992E+00 | -1.5038737E+01 | 1.1992391E+01 | 5.4727245E-01 |
| 4 | -22.341937 | -2.0080661E-01 | 6.6870215E-02 | 3.9330094E-01 | -2.378497E-01 | -1.256593E-01 | -6.1906542E-02 | 1.9310267E-01 |
| 5 | -8.1610948 | -6.5599294E-02 | 5.2557825E-02 | 1.0894555E-01 | -3.5570373E-02 | -9.7827213E-02 | 3.2847944E-02 | 1.7805989E-02 |
| 6 | 7.4260955 | -1.1075503E-01 | 1.9837458E-01 | -2.8524466E-01 | -2.2546628E-02 | 5.4288964E-01 | 7.1465249E-02 | -2.2249763E+00 |
| 7 | -91.956237 | -1.7239464E-01 | 2.7136694E-01 | -2.7568406E-01 | -6.7045215E-02 | 1.1421109E-01 | 6.5867273E-01 | -1.2129957E+00 |
| 8 | 99 | -7.3056993E-02 | -1.7373811E-01 | 6.6927971E-01 | -1.9385013E+00 | 3.2154541E+00 | -2.2789978E+00 | -5.6524077E-01 |
| 9 | 0.5164298 | 2.1903393E-02 | 1.5794629E-01 | -1.8806388E-01 | -4.6468332E-01 | 1.2177776E+00 | -1.2072675E+00 | 5.4932585E-01 |
| 10 | -4.0157435 | 1.025072E-01 | 2.1202886E-01 | -2.9179397E-01 | -1.5249764E-01 | 2.6982005E-01 | -5.9058199E-02 | -9.0412044E-04 |
| 11 | -0.89990244 | 1.1006104E-01 | 6.7553347E-02 | -9.6260784E-02 | -3.4721686E-02 | 3.4909019E-02 | -3.9578971E-03 | 2.5072851E-02 |
| 12 | 9.689633 | -9.517469E-02 | 3.5083247E-02 | 4.1025369E-03 | -7.5361567E-03 | 2.3229303E-04 | 2.1825379E-03 | -1.0074721E-04 |
| 13 | -6.8744527 | -5.6858313E-02 | 3.2805303E-02 | -8.1121962E-03 | 4.852015E-04 | 1.4584028E-04 | -2.6077397E-05 | 7.3451113E-08 |

| surface | A11 | A12 | A13 | A14 |
|---|---|---|---|---|
| 2 | -2.6168086E-01 | -2.8800319E-01 | 2.1618223E-01 | -4.3866994E-02 |
| 3 | -9.7418531E+00 | 8.5513811E+00 | -3.3049175E+00 | 5.0321622E-01 |
| 4 | -9.5319273E-02 | 1.5245115E-01 | -1.661181E-01 | 5.2885732E-02 |
| 5 | 2.9337963E-02 | -3.7587763E-02 | 1.1111709E-02 | -5.5010293E-04 |
| 6 | 3.6234216E+00 | -2.6781318E+00 | 9.6823851E-01 | -1.3818648E-01 |
| 7 | 6.4690933E-01 | 8.7008966E-02 | -1.8638519E-01 | 4.5370337E-02 |
| 8 | 2.2150445E+00 | -1.6541113E+00 | 5.6669563E-01 | -7.8160525E-02 |
| 9 | 2.5738979E-02 | -1.5323942E-01 | 6.5030992E-02 | -8.974464E-03 |
| 10 | -2.9760288E-02 | 2.0829141E-02 | -4.3969599E-03 | 2.2382844E-04 |
| 11 | -2.9333712E-02 | 1.2632008E-02 | -2.4266404E-03 | 1.759154E-04 |
| 12 | -5.3646977E-04 | 1.9075522E-04 | -2.3322504E-05 | 8.4287851E-07 |
| 13 | -1.6483868E-06 | 8.0219012E-07 | -1.2955793E-07 | 7.5365116E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.22 | mm | 0.0209 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.17 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
