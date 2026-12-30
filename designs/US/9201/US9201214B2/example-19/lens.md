# Wide-angle lens, 3 elements, 1.4 mm, f/2.4

- lens: US9201214B2/example-19
- source: US9201214B2
- example: Example 19, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.4
- f_number: 2.4
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 3 elements and 4 aspheric surfaces. The focal length is 1.4 mm at f/2.4, with a half field of 65
degrees.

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
| 1 | 150.5336 | 1.0449 | 1.6779 / 55.3 | element 1 |
| 2 | 3.0924 | 1.52 | air |  |
| 3 | 9.9348 | 3.0824 | 1.69542 / 21.9 | element 2, asphere |
| 4 | 50 | 0.2757 | air | asphere |
| 5 | infinity | 0.2116 | air |  |
| 6 | -7.6926 | 1.5673 | 1.53391 / 55.9 | element 3, asphere |
| 7 | -1.0327 | 0.5224 | air | asphere |
| 8 | infinity | 0.5224 | 1.5168 / 64.2 |  |
| 9 | infinity | 1.7582 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -413.7468 | -3.5750645E-02 | 1.1423090E-01 | -7.0835525E-02 | 1.4836617E-02 | 2.6536816E-03 | -6.2328078E-04 | -2.7391353E-04 | -2.2149188E-05 | 1.2872702E-05 | 6.2260049E-06 | 1.3175666E-06 | -2.0697099E-08 | -1.1103928E-07 | -6.4027932E-09 | 1.9098273E-09 | 6.2704265E-11 | -5.4502305E-10 | -6.1436483E-10 |
| 4 | -7.3162568e+11 | -7.3937359E-02 | 2.9155237E-01 | -2.9974356E-01 | 1.0793369E-01 | 6.5129146E-03 | -4.0953577E-04 | 9.6706298E-03 | 1.0447808E-02 | 2.7096782E-03 | -9.8758019E-03 | -3.0386620E-02 | -3.2371076E-02 | 3.8760469E-02 | 1.5414816E-04 | 2.1055085E-03 | 0.0000000E+00 | 0.0000000E+00 | 0.0000000E+00 |
| 6 | -1 | 5.4894469E-02 | -2.2330185E-01 | -8.3790178E-02 | -8.1707512E-02 | 3.0923759E-01 | 5.9048437E-01 | 6.4244367E-01 | 2.6087348E-02 | -1.6434370E+00 | -4.9076276E+00 | -2.7125697E+00 | 1.2024307E+01 | 6.7986606E+00 | -1.1248741E+01 | 0.0000000E+00 | 0.0000000E+00 | 0.0000000E+00 | 0.0000000E+00 |
| 7 | -0.69436608 | 1.4859325E-02 | 1.1594221E-01 | -2.6797508E-01 | 9.1879602E-02 | 1.2432369E-01 | -5.6269869E-03 | -1.1318742E-01 | 3.7803695E-02 | 3.8424684E-03 | 5.2989625E-03 | 1.4760152E-03 | -6.4090909E-03 | -1.0915322E-03 | 7.8777111E-04 | 1.4575106E-03 | 1.3835533E-03 | -2.6542115E-04 | -6.3086296E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.4 | mm | 0.051 | printed | lens table of Example 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
- K: the patent prints KA, which is K + 1.
