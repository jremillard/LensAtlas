# Miniature camera lens, 4 elements, 4.383 mm, f/2.82

- lens: US8514503B2/example-6
- source: US8514503B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.383
- f_number: 2.82
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens, imaging apparatus and
information terminal apparatus". It has 4 elements and 8 aspheric surfaces. The focal length is
4.383 mm at f/2.82.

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
| 1 | infinity | -0.1 | air | stop |
| 2 | 2.144 | 0.811 | 1.531 / 55.35 | element 1, asphere |
| 3 | 77.158 | 0.105 | air | asphere |
| 4 | 4.65 | 0.479 | 1.614 / 25.3 | element 2, asphere |
| 5 | 2.922 | 0.861 | air | asphere |
| 6 | -25.222 | 0.722 | 1.531 / 55.35 | element 3, asphere |
| 7 | -2.171 | 0.571 | air | asphere |
| 8 | -3122.258 | 0.49 | 1.51 / 56.45 | element 4, asphere |
| 9 | 1.41 | 0.7 | air | asphere |
| 10 | infinity | 0.145 | 1.516 / 64.14 |  |
| 11 | infinity | 0.095 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | -1.2085225 | -7.319952E-03 | 3.272804E-02 | -8.044216E-02 | -3.787864E-03 | 1.413319E-01 | -1.236396E-01 | -5.04518E-02 | 4.603768E-02 |
| 3 | -96 | -1.412142E-03 | -2.574476E-01 | 4.702602E-02 | 1.039521E-02 | 4.51541E-02 | -3.060046E-02 | 1.296446E-01 | -1.134529E-01 |
| 4 | -49.159815 | -2.458837E-02 | -9.792371E-02 | -1.579467E-01 | 1.260639E-01 | -2.862985E-03 | 3.914439E-02 | 1.852697E-01 | -1.649477E-01 |
| 5 | -9.3223394 | 3.218396E-02 | -1.179835E-01 | 1.928889E-01 | -1.390448E-01 | -3.343169E-02 | 7.110589E-02 | 8.221902E-02 | -6.631041E-02 |
| 6 | -10.795354 | 1.986006E-02 | -5.868542E-02 | 3.923382E-02 | 6.000063E-02 | -8.202073E-02 | -1.163952E-02 | 5.168887E-02 | -2.034274E-02 |
| 7 | -41.066073 | -2.042852E-01 | 2.252329E-02 | 8.870748E-02 | -2.429529E-02 | -1.490658E-02 | 4.488162E-03 | 7.384765E-03 | -3.027547E-03 |
| 8 | -90 | -1.945381E-01 | -2.728447E-02 | -7.323193E-03 | 1.94276E-02 | 1.185787E-02 | -2.367091E-03 | -1.269841E-03 | -1.240377E-05 |
| 9 | -7.5586934 | -1.081213E-01 | 2.652238E-02 | -2.004358E-02 | 2.346485E-02 | -1.482366E-02 | 2.113708E-03 | 1.413156E-03 | -4.326147E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.383 | mm | 0.0175 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
