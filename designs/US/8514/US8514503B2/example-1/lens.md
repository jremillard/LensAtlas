# Miniature camera lens, 4 elements, 4.905 mm, f/2.8

- lens: US8514503B2/example-1
- source: US8514503B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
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
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.548 | 0.696 | 1.51 / 56.45 | element 1, asphere |
| 2 | -10.652 | 0.102 | air | asphere |
| 3 | -15.482 | 0.445 | 1.614 / 25.3 | element 2, asphere |
| 4 | 3.724 | 0.877 | air | asphere |
| 5 | -3.7 | 1.156 | 1.534 / 55.89 | element 3, asphere |
| 6 | -1.644 | 0.226 | air | asphere |
| 7 | 100 | 0.586 | 1.534 / 55.89 | element 4, asphere |
| 8 | 1.716 | 0.547 | air | asphere |
| 9 | infinity | 0.3 | 1.516 / 64.14 |  |
| 10 | infinity | 0.442 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.94109623 | 5.73124538E-03 | 8.19049264E-03 | 5.04580945E-02 | -7.77059084E-02 | 7.722215E-02 | -3.75285224E-02 | 2.06149878E-02 |
| 2 | 98 | -3.53601507E-03 | 6.33160588E-02 | -8.19974002E-02 | 1.77234283E-02 | 8.02947673E-02 | -1.25671633E-01 | -4.34779959E-02 |
| 3 | 48.411473 | 1.07783752E-02 | 1.77796553E-02 | -2.48920051E-02 | 8.07027444E-02 | -1.05388519E-01 | -8.13069661E-02 | 9.081574E-02 |
| 4 | 11.6069529 | 3.45852526E-02 | -8.11576161E-02 | 1.56081941E-01 | -1.0074398E-01 | -2.7936227E-02 | 2.12083243E-02 | 2.85589159E-02 |
| 5 | 8.92050678 | 1.24193224E-03 | -5.29959906E-02 | 2.26056451E-02 | -4.18119857E-03 | -3.52586558E-02 | 7.02814341E-03 | 3.20788047E-02 |
| 6 | -9.06230544 | -1.70145682E-01 | 1.78811867E-03 | 5.24083596E-02 | -1.10938556E-02 | -8.7128286E-03 | -1.26335568E-03 | 2.99933769E-03 |
| 7 | -51 | -2.07757786E-01 | 6.43148814E-02 | -7.55457843E-03 | 7.01731478E-03 | 6.9008978E-03 | -3.13049206E-03 | -1.07285815E-03 |
| 8 | -7.9019886 | -9.00109492E-02 | 3.16189836E-02 | -3.54294202E-02 | 3.03001592E-02 | -1.20545892E-02 | 6.57538683E-04 | 7.76299108E-04 |

| surface | A10 |
|---|---|
| 1 | -2.95137893E-02 |
| 2 | 7.70500356E-02 |
| 3 | 1.97571846E-02 |
| 4 | 1.65927247E-04 |
| 5 | -2.78385586E-02 |
| 6 | 2.24507331E-05 |
| 7 | 3.50210112E-04 |
| 8 | -1.60567094E-04 |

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
