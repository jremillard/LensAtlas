# Miniature camera lens, 4 elements, 4.916 mm, f/2.8

- lens: US8514503B2/example-3
- source: US8514503B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.916
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens, imaging apparatus and
information terminal apparatus". It has 4 elements and 8 aspheric surfaces. The focal length is
4.916 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.13 | air | stop |
| 2 | 1.669 | 0.807 | 1.531 / 55.35 | element 1, asphere |
| 3 | 56.301 | 0.1 | air | asphere |
| 4 | 8.065 | 0.479 | 1.614 / 25.3 | element 2, asphere |
| 5 | 2.492 | 0.905 | air | asphere |
| 6 | -9.433 | 1.04 | 1.531 / 55.35 | element 3, asphere |
| 7 | -2.932 | 0.539 | air | asphere |
| 8 | -997.097 | 0.494 | 1.51 / 56.45 | element 4, asphere |
| 9 | 2.311 | 0.7 | air | asphere |
| 10 | infinity | 0.145 | 1.516 / 64.14 |  |
| 11 | infinity | 0.077 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.83381396 | -2.559932E-03 | 3.391533E-02 | -1.260776E-02 | -3.748904E-02 | 1.014358E-01 | -8.358396E-02 | 2.628505E-02 | -9.038488E-03 |
| 3 | -100 | -5.256478E-03 | 2.729686E-03 | 1.908192E-02 | -9.542736E-02 | 3.355523E-03 | -4.070832E-02 | 1.235852E-01 | -7.371302E-02 |
| 4 | -0.81814305 | -1.545175E-02 | 4.452476E-02 | -9.676714E-02 | 7.497131E-02 | -1.22716E-01 | -5.643276E-02 | 1.863406E-01 | -8.451306E-02 |
| 5 | -3.3437131 | 3.078224E-02 | -6.382933E-02 | 2.370066E-01 | -1.634571E-01 | -7.023053E-02 | 6.04908E-02 | 9.077329E-02 | -4.787799E-02 |
| 6 | -11.001819 | -9.46041E-03 | -3.589711E-02 | 1.19954E-02 | 3.584961E-02 | -7.710569E-02 | 4.557435E-03 | 5.896049E-02 | -3.153702E-02 |
| 7 | -51.000764 | -1.814967E-01 | 4.101796E-03 | 6.794501E-02 | -2.960442E-02 | -1.41404E-02 | 5.930307E-03 | 7.983866E-03 | -3.199146E-03 |
| 8 | -91 | -1.816483E-01 | -2.773338E-02 | -9.702487E-03 | 1.712598E-02 | 1.053806E-02 | -2.84802E-03 | -1.234266E-03 | 2.238042E-04 |
| 9 | -10.465873 | -9.864052E-02 | 1.691079E-02 | -2.715556E-02 | 2.624295E-02 | -1.47509E-02 | 2.047194E-03 | 1.386765E-03 | -4.408889E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.916 | mm | 0.0197 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
