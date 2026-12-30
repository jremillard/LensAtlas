# Wide-angle lens, 4 elements, 0.747 mm, f/2.8

- lens: US8189271B2/example-4
- source: US8189271B2
- example: Example 4, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.747
- f_number: 2.8
- half_field_deg: 109.1
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It
has 4 elements and 6 aspheric surfaces. The focal length is 0.747 mm at f/2.8, with a half field of
109.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 109.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.1341 | 1.1 | 1.7762 / 49.6 | element 1 |
| 2 | 4.1108 | 2.5578 | air |  |
| 3 | -1.3549 | 1.1 | 1.5334 / 55.4 | element 2, asphere |
| 4 | 482.1259 | 0.4439 | air | asphere |
| 5 | 2.9911 | 2.0417 | 1.61965 / 25.5 | element 3, asphere |
| 6 | -8.5307 | 0.6429 | air | asphere |
| 7 | infinity | 0.05 | air | stop |
| 8 | 48.1089 | 1.6665 | 1.5334 / 55.4 | element 4, asphere |
| 9 | -0.9264 | 1.767651 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 3.31724E-01 | -9.84286E-02 | 8.54765E-03 | -5.06418E-04 | -2.97624E-03 | 1.43933E-03 | 1.11682E-04 |
| 4 | -1 | 7.23641E-01 | -5.1561E-01 | 3.75495E-01 | 2.90164E-01 | -1.87131E-01 | -2.3626E-01 | -3.40217E-02 |
| 5 | -1 | 3.29948E-01 | -3.23722E-01 | 3.21426E-01 | 3.65941E-02 | -3.55934E-01 | 3.04225E-01 | -1.03584E-01 |
| 6 | -1 | 1.79324E-02 | 1.63099E-01 | -3.11678E-01 | 8.00877E-02 | 4.61247E-01 | -4.05123E-01 | -5.28966E-02 |
| 8 | -1 | 1.30391E-01 | -1.42754E+00 | 2.70107E+00 | 1.727E+01 | -1.16005E+02 | 2.56208E+02 | -2.44764E+02 |
| 9 | -1 | 1.0763E-01 | -8.8765E-01 | 2.86916E+00 | -4.12754E+00 | 1.64737E+00 | 9.27964E-01 | 1.26283E+00 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -4.54896E-05 | -1.22659E-05 | -2.9601E-06 | -1.40888E-06 | 8.92306E-07 | -4.38388E-08 | 3.33128E-08 |
| 4 | 8.02791E-02 | 5.61206E-02 | -1.45366E-02 | 1.0673E-02 | -8.9784E-03 | -4.79673E-03 | -1.75237E-03 |
| 5 | 3.0654E-02 | -2.60844E-02 | 3.17014E-03 | -4.84801E-03 | 4.89392E-03 | 2.89659E-03 | 2.0405E-03 |
| 6 | -3.14003E-01 | 3.64803E-01 | 5.47454E-01 | -3.3942E-01 | -1.72187E-01 | -4.31754E-02 | -8.81009E-02 |
| 8 | 3.37553E+02 | 2.56704E+01 | -5.1164E+03 | 1.20725E+04 | -5.0325E+03 | -9.33913E+02 | -2.58986E+04 |
| 9 | -1.23575E+00 | -4.7893E+00 | 5.97614E+00 | -1.28573E+00 | -4.96596E-02 | -7.04167E-01 | -1.42738E-02 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 2.98323E-09 | -4.32091E-09 | -6.20983E-10 | 2.33047E-10 |
| 4 | 8.18736E-04 | 7.11272E-04 | 6.68789E-04 | -3.58305E-04 |
| 5 | -2.53706E-03 | 1.18633E-04 | -5.80459E-04 | 3.61968E-04 |
| 6 | -1.69928E-01 | 3.74183E-01 | 6.73019E-02 | -1.32883E-01 |
| 8 | 2.83049E+04 | 4.03996E+04 | -7.50272E+04 | 3.10474E+04 |
| 9 | 3.51491E-01 | -5.75321E-02 | 2.63638E-03 | -1.37522E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.747 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.768 | mm | 0.01 | printed | table 13 in text.md, a length in air |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
