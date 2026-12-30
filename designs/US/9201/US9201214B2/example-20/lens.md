# Wide-angle lens, 3 elements, 1.33 mm, f/2.8

- lens: US9201214B2/example-20
- source: US9201214B2
- example: Example 20, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.33
- f_number: 2.8
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 3 elements and 4 aspheric surfaces. The focal length is 1.33 mm at f/2.8, with a half field of
65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 169.0929 | 1.0004 | 1.804 / 46.6 | element 1 |
| 2 | 2.7735 | 1.55 | air |  |
| 3 | 2.9104 | 2 | 1.67746 / 22.4 | element 2, asphere |
| 4 | 100 | 0.12 | air | asphere |
| 5 | infinity | 0.2068 | air |  |
| 6 | -2.721 | 1.5024 | 1.53391 / 55.9 | element 3, asphere |
| 7 | -0.8632 | 0.5 | air | asphere |
| 8 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 9 | infinity | 1.2729 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -4.9763058 | -4.2367973E-02 | 1.4497694E-01 | -7.7653570E-02 | 1.8068285E-02 | 3.3270912E-03 | -8.1434479E-04 | -3.7024281E-04 | 1.3074683E-06 | 4.9775587E-05 | 3.1008003E-05 | 1.5108521E-05 | 7.0632621E-06 | 3.1966590E-06 | 1.2137519E-06 | 4.3341260E-08 | -5.1727597E-07 | -7.2178181E-07 | -8.0319765E-07 |
| 4 | -2.8741953e+11 | -5.8316926E-02 | 2.7084366E-01 | -3.7728729E-01 | 2.5045865E-01 | 3.2336793E-01 | 3.3790629E-01 | -8.8222175E-01 | -6.3274101E+00 | -3.9491495E+00 | 3.2893820E+01 | -3.4452442E+00 | -5.4844271E+01 | 6.3386739E+01 | -2.2718490E+01 | -1.4022310E+01 | 0.0000000E+00 | 0.0000000E+00 | 0.0000000E+00 |
| 6 | -1 | 1.5133819E-02 | -3.3460549E-01 | -1.1774542E-01 | -2.9815848E-01 | 1.8447018E-01 | 9.8178451E-01 | 2.0553115E+00 | 2.8039557E+00 | -7.5442924E+00 | -2.6839214E+00 | -1.7734557E+01 | 3.8903926E+01 | -5.2373295E+01 | 5.7798592E+01 | 0.0000000E+00 | 0.0000000E+00 | 0.0000000E+00 | 0.0000000E+00 |
| 7 | -0.68966835 | 1.3006540E-02 | 8.5479187E-02 | -2.7829078E-01 | 1.3500143E-01 | 1.6613321E-01 | -1.4116291E-02 | -1.7090453E-01 | 4.5165148E-02 | -4.1540494E-03 | 7.4283699E-04 | -2.3770629E-03 | -1.2236581E-02 | -1.3826911E-03 | 8.6486051E-03 | 5.4458071E-03 | 5.9562774E-03 | -1.0645548E-03 | -3.7513514E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.33 | mm | 0.006 | printed | lens table of Example 20 in text.md |
| f_element1 | focal length of element 1 in air |  | -3.52 | mm | 0.0282 | printed | lens table of Example 20 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
- K: the patent prints KA, which is K + 1.
