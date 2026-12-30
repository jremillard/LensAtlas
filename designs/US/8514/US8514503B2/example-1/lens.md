# Miniature camera lens, 4 elements, 4.905 mm, f/2.8

- lens: US8514503B2/example-1
- source: US8514503B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.905
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens, imaging apparatus and
information terminal apparatus". It has 4 elements and 8 aspheric surfaces. The focal length is
4.905 mm at f/2.8.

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
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.548 | 0.696 | 1.51 / 56.45 | element 1, asphere |
| 3 | -10.652 | 0.102 | air | asphere |
| 4 | -15.482 | 0.445 | 1.614 / 25.3 | element 2, asphere |
| 5 | 3.724 | 0.877 | air | asphere |
| 6 | -3.7 | 1.156 | 1.534 / 55.89 | element 3, asphere |
| 7 | -1.644 | 0.226 | air | asphere |
| 8 | 100 | 0.586 | 1.534 / 55.89 | element 4, asphere |
| 9 | 1.716 | 0.547 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.14 |  |
| 11 | infinity | 0.442 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.94109623 | 5.731245E-03 | 8.190493E-03 | 5.045809E-02 | -7.770591E-02 | 7.722215E-02 | -3.752852E-02 | 2.061499E-02 | -2.951379E-02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 98 | -3.536015E-03 | 6.331606E-02 | -8.19974E-02 | 1.772343E-02 | 8.029477E-02 | -1.256716E-01 | -4.3478E-02 | 7.705004E-02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 48.411473 | 1.077838E-02 | 1.777966E-02 | -2.489201E-02 | 8.070274E-02 | -1.053885E-01 | -8.130697E-02 | 9.081574E-02 | 1.975718E-02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 11.606953 | 3.458525E-02 | -8.115762E-02 | 1.560819E-01 | -1.00744E-01 | -2.793623E-02 | 2.120832E-02 | 2.855892E-02 | 1.659272E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 8.9205068 | 1.241932E-03 | -5.299599E-02 | 2.260565E-02 | -4.181199E-03 | -3.525866E-02 | 7.028143E-03 | 3.20788E-02 | -2.783856E-02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | -9.0623054 | -1.701457E-01 | 1.788119E-03 | 5.240836E-02 | -1.109386E-02 | -8.712829E-03 | -1.263356E-03 | 2.999338E-03 | 2.245073E-05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | -51 | -2.077578E-01 | 6.431488E-02 | -7.554578E-03 | 7.017315E-03 | 6.900898E-03 | -3.130492E-03 | -1.072858E-03 | 3.502101E-04 | 9.699582E-06 | 8.296218E-06 | 3.324659E-06 | 1.142451E-06 | -3.669252E-07 | -2.854181E-07 |
| 9 | -7.9019886 | -9.001095E-02 | 3.161898E-02 | -3.542942E-02 | 3.030016E-02 | -1.205459E-02 | 6.575387E-04 | 7.762991E-04 | -1.605671E-04 | 1.436834E-06 | 7.193818E-07 | -1.619363E-07 | -4.644676E-08 | 4.225989E-08 | 2.399317E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.905 | mm | 0.0196 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
