# Optical disc lens or collimator, 4 elements, 4.45 mm

- lens: US8508862B2/example-2
- source: US8508862B2
- example: Example 2, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.45
- f_number: not given
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Fujifilm Corporation from the patent "Image pickup lens and
image pickup apparatus". It has 4 elements and 6 aspheric surfaces. The focal length is 4.45 mm,
with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.1912 | 0.9 | 1.58913 / 61.2 | element 1 |
| 2 | 6.6386 | 6.078 | air |  |
| 3 | 6.5919 | 2.998 | 1.69098 / 53 | element 2, asphere |
| 4 | -4.7202 | 0.331 | air | asphere |
| 5 | infinity | 1.074 | air | stop |
| 6 | -1.9901 | 0.701 | 1.614 / 25.5 | element 3, asphere |
| 7 | 10.5287 | 0.203 | air | asphere |
| 8 | 2.2688 | 2 | 1.53391 / 56 | element 4, asphere |
| 9 | -8.8239 | 4.201 | air | asphere |
| 10 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -4.679224993E-04 | -1.280598553E-03 | 1.990054561E-03 | -5.223814722E-05 | -1.271119698E-03 | 8.592270846E-04 | -2.319488692E-04 |
| 4 | 0 | -1.828665928E-03 | 1.62861973E-03 | -3.032541086E-04 | -3.955486893E-04 | -4.199751115E-04 | 6.414328213E-04 | -2.629730786E-04 |
| 6 | 0 | 7.139664666E-03 | 5.135506914E-03 | -2.692152193E-03 | -4.433300566E-03 | 1.067722473E-03 | 1.433972836E-03 | -7.827730526E-04 |
| 7 | 0 | 1.545838816E-02 | 2.526382895E-03 | -1.21020358E-02 | -2.538678624E-03 | 2.891342505E-03 | -1.898149173E-04 | 1.957205568E-05 |
| 8 | 0 | 1.247167077E-02 | -7.594276187E-03 | 1.046830026E-04 | 2.08827303E-04 | -4.077777279E-04 | -2.372916061E-04 | 3.917818485E-04 |
| 9 | 0 | 1.898559778E-03 | 5.96088765E-03 | 1.496557471E-03 | 7.986443273E-04 | -7.652755143E-04 | 5.512776333E-05 | 1.200995346E-04 |

| surface | A10 |
|---|---|
| 3 | 2.288503764E-05 |
| 4 | 3.584034089E-05 |
| 6 | 1.186065918E-04 |
| 7 | -4.410514797E-05 |
| 8 | -9.503212954E-05 |
| 9 | -1.834529273E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.45 | mm | 0.0178 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
