# Miniature camera lens, 4 elements, 5.379 mm, f/2.77

- lens: US8514503B2/example-5
- source: US8514503B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.379
- f_number: 2.77
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens, imaging apparatus and
information terminal apparatus". It has 4 elements and 8 aspheric surfaces. The focal length is
5.379 mm at f/2.77.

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
| 2 | 3.089 | 1.223 | 1.51 / 55.94 | element 1, asphere |
| 3 | -7.354 | 0.121 | air | asphere |
| 4 | 25.493 | 0.517 | 1.614 / 25.3 | element 2, asphere |
| 5 | 4.605 | 1.078 | air | asphere |
| 6 | -7.254 | 1.1 | 1.51 / 55.94 | element 3, asphere |
| 7 | -1.258 | 0.12 | air | asphere |
| 8 | infinity | 0.83 | 1.51 / 55.94 | element 4, asphere |
| 9 | 1.243 | 0.761 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.14 |  |
| 11 | infinity | 0.757 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.19467213 | 1.04397E-03 | -3.854587E-03 | -5.669448E-03 | 2.890664E-04 | 2.97777E-04 | 8.14432E-04 | -2.370325E-03 | 6.535388E-04 |
| 3 | -17.56088 | -1.795894E-02 | -1.358925E-03 | -2.369394E-02 | 1.627643E-04 | 2.676038E-03 | 1.058748E-03 | -5.920707E-04 | 1.101738E-03 |
| 4 | -17.172179 | -2.039733E-02 | -9.370193E-03 | -2.309358E-02 | 2.434239E-02 | -2.42815E-02 | -1.016337E-02 | 3.150103E-02 | -1.080972E-02 |
| 5 | -12.660851 | 2.154669E-02 | -6.617008E-02 | 8.464524E-02 | -3.886349E-02 | -1.938034E-02 | 9.984676E-03 | 9.769729E-03 | -4.525914E-03 |
| 6 | 8.0954289 | 1.314712E-02 | -1.273391E-02 | -2.097787E-03 | 1.00025E-02 | -3.485799E-03 | -1.724749E-03 | 1.999679E-03 | -8.65649E-04 |
| 7 | -5.6360455 | -9.713716E-02 | 7.470039E-03 | 1.625708E-02 | -3.021219E-03 | -8.009991E-04 | 4.68694E-04 | 6.049526E-04 | -9.368671E-05 |
| 8 | -1 | -6.543921E-02 | 3.305732E-03 | -8.892413E-03 | 2.165296E-03 | 2.523263E-03 | -3.006538E-04 | -9.120131E-05 | -2.260025E-06 |
| 9 | -6.4996972 | 1.403482E-02 | -6.509512E-02 | 3.138788E-02 | -4.396672E-03 | -1.308382E-03 | 2.440012E-04 | 1.082018E-04 | -2.638262E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.379 | mm | 0.0215 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
