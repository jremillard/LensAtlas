# Miniature camera lens, 4 elements, 4.927 mm, f/2.8

- lens: US8514503B2/example-2
- source: US8514503B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.927
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens, imaging apparatus and
information terminal apparatus". It has 4 elements and 8 aspheric surfaces. The focal length is
4.927 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.519 | 0.687 | 1.51 / 56.45 | element 1, asphere |
| 2 | -10.244 | 0.102 | air | asphere |
| 3 | -11.741 | 0.417 | 1.614 / 25.3 | element 2, asphere |
| 4 | 3.987 | 0.879 | air | asphere |
| 5 | -3.23 | 1.157 | 1.534 / 55.89 | element 3, asphere |
| 6 | -1.619 | 0.225 | air | asphere |
| 7 | 100 | 0.625 | 1.534 / 55.89 | element 4, asphere |
| 8 | 1.744 | 0.547 | air | asphere |
| 9 | infinity | 0.3 | 1.516 / 64.14 |  |
| 10 | infinity | 0.445 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.76606846 | 3.22824978E-03 | 1.50182692E-02 | 3.8467959E-02 | -8.44074585E-02 | 8.35244711E-02 | -2.21804954E-02 | 2.8100022E-02 |
| 2 | 98 | -5.39893268E-03 | 7.91822018E-02 | -7.94468041E-02 | 5.07474686E-03 | 7.56803707E-02 | -1.17618644E-01 | -3.36223731E-02 |
| 3 | 48.411473 | 9.92691339E-03 | 4.5933687E-02 | -3.24320532E-02 | 7.15244833E-02 | -1.05903962E-01 | -7.87390826E-02 | 9.2976721E-02 |
| 4 | 14.522076 | 3.4414969E-02 | -6.80211372E-02 | 1.57832267E-01 | -1.07164138E-01 | -3.10725069E-02 | 2.64893337E-02 | 2.79160102E-02 |
| 5 | 6.77452581 | -9.20793064E-04 | -4.62512329E-02 | 1.865629E-02 | -9.40218991E-03 | -3.79102187E-02 | 1.02471205E-02 | 3.76472946E-02 |
| 6 | -8.03270868 | -1.63044643E-01 | -3.99798971E-03 | 5.10116756E-02 | -1.15116253E-02 | -8.96230933E-03 | -1.30636189E-03 | 3.14691744E-03 |
| 7 | -51 | -2.08460388E-01 | 6.46730301E-02 | -7.71027651E-03 | 6.82272135E-03 | 6.79255299E-03 | -3.1689943E-03 | -1.08076889E-03 |
| 8 | -8.37618128 | -8.80998496E-02 | 3.09233469E-02 | -3.52050159E-02 | 3.03450271E-02 | -1.20695604E-02 | 6.44024574E-04 | 7.71279581E-04 |

| surface | A10 |
|---|---|
| 1 | -5.04004382E-02 |
| 2 | 6.31297612E-02 |
| 3 | 1.45181275E-02 |
| 4 | -1.2807104E-03 |
| 5 | -3.21032729E-02 |
| 6 | 2.74393865E-04 |
| 7 | 3.53143722E-04 |
| 8 | -1.61355248E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.927 | mm | 0.0197 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
