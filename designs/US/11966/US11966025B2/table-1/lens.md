# Miniature camera lens, 9 elements, 3.886 mm, f/1.9

- lens: US11966025B2/table-1
- source: US11966025B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.886
- f_number: 1.9
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd from the patent "Camera optical
lens". It has 9 elements and 18 aspheric surfaces. The focal length is 3.886 mm at f/1.9, with a
half field of 36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.313 | air | stop in the patent, stop |
| 2 | 1.748 | 0.202 | 1.544 / 55.9 | 1 in the patent, element 1, asphere |
| 3 | 1.439 | 0.029 | air | 2 in the patent, asphere |
| 4 | 1.51 | 0.543 | 1.544 / 55.9 | 3 in the patent, element 2, asphere |
| 5 | 22.547 | 0.047 | air | 4 in the patent, asphere |
| 6 | 3.454 | 0.228 | 1.639 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 1.789 | 0.166 | air | 6 in the patent, asphere |
| 8 | 4.815 | 0.428 | 1.544 / 55.9 | 7 in the patent, element 4, asphere |
| 9 | -25.27 | 0.158 | air | 8 in the patent, asphere |
| 10 | -10.623 | 0.226 | 1.544 / 55.9 | 9 in the patent, element 5, asphere |
| 11 | -11.639 | 0.171 | air | 10 in the patent, asphere |
| 12 | -33.13 | 0.305 | 1.544 / 55.9 | 11 in the patent, element 6, asphere |
| 13 | -11.176 | 0.076 | air | 12 in the patent, asphere |
| 14 | -2.571 | 0.333 | 1.639 / 23.5 | 13 in the patent, element 7, asphere |
| 15 | -3.33 | 0.034 | air | 14 in the patent, asphere |
| 16 | 2.491 | 0.554 | 1.544 / 55.9 | 15 in the patent, element 8, asphere |
| 17 | 4.457 | 0.438 | air | 16 in the patent, asphere |
| 18 | 8.036 | 0.419 | 1.535 / 55.7 | 17 in the patent, element 9, asphere |
| 19 | 1.69 | 0.35 | air | 18 in the patent, asphere |
| 20 | infinity | 0.21 | 1.517 / 64.2 | 19 in the patent |
| 21 | infinity | 0.099 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.080064 | -5.8836E-03 | -2.4711E-02 | 5.2026E-02 | -6.526E-02 | 4.4161E-02 | -1.2017E-02 | 1.8918E-04 |
| 3 | -0.36131 | -2.5941E-02 | -9.2054E-03 | -5.2222E-03 | 2.4631E-04 | 4.9127E-03 | 4.6166E-03 | -1.228E-03 |
| 4 | -0.15938 | -1.2659E-02 | -9.4994E-03 | -2.3071E-03 | 7.3474E-04 | 1.0616E-03 | 3.5343E-04 | 2.2093E-04 |
| 5 | 187.58 | -1.2067E-01 | 3.5659E-01 | -5.0019E-01 | 3.7422E-01 | -1.5569E-01 | 2.3409E-02 | 2.7739E-03 |
| 6 | -46.11 | -1.5901E-01 | 3.9381E-01 | -5.2132E-01 | 3.7235E-01 | -1.4791E-01 | 3.0621E-02 | -1.7344E-03 |
| 7 | -15.57 | 1.1323E-01 | -2.3058E-01 | 4.7282E-01 | -5.462E-01 | 3.293E-01 | -5.8454E-02 | -1.0271E-02 |
| 8 | -4.7838 | -6.0823E-03 | -1.9613E-02 | 3.4107E-02 | -2.8252E-02 | 3.056E-02 | -5.1094E-03 | 5.2875E-04 |
| 9 | 487.34 | -9.7748E-03 | -3.2182E-02 | 3.7837E-03 | -4.5516E-04 | 3.6338E-03 | 2.0718E-04 | -1.8453E-03 |
| 10 | 90.669 | -5.1694E-02 | 1.8837E-03 | -1.8048E-02 | -6.9025E-03 | -2.667E-03 | -1.6381E-03 | -1.104E-03 |
| 11 | 77.114 | -4.7355E-02 | -2.0001E-02 | 5.3041E-03 | -1.1477E-02 | -4.6245E-03 | -7.1141E-04 | 1.9341E-03 |
| 12 | -6565.2 | -6.3612E-02 | -6.3344E-02 | -3.0501E-02 | 3.5393E-03 | 1.5097E-03 | 1.7324E-03 | 1.1516E-03 |
| 13 | 72.417 | -1.3624E-01 | 1.0389E-01 | -1.2664E-01 | -1.2461E-01 | 3.094E-01 | -2.0435E-01 | 4.6563E-02 |
| 14 | 0.65606 | -1.5769E-02 | 2.3163E-01 | -4.2989E-01 | 3.973E-01 | -1.7417E-01 | 2.4607E-02 | 1.1562E-03 |
| 15 | -37.412 | -1.49E-01 | 2.563E-01 | -3.0543E-01 | 2.176E-01 | -8.0413E-02 | 1.1723E-02 | -2.6436E-05 |
| 16 | -12.535 | -6.2328E-02 | 4.8671E-02 | -9.6789E-02 | 5.2489E-02 | -1.5773E-02 | 2.8711E-03 | -1.4645E-04 |
| 17 | -36.678 | -1.7602E-02 | 9.8385E-03 | -2.5881E-02 | 1.1269E-02 | -1.7364E-03 | 8.1882E-05 | 2.3007E-07 |
| 18 | -14.856 | -3.4168E-01 | 1.869E-01 | -5.8616E-02 | 1.3553E-02 | -2.2717E-03 | 2.2987E-04 | -1.073E-05 |
| 19 | -3.2686 | -2.3348E-01 | 1.584E-01 | -7.4792E-02 | 2.2822E-02 | -4.1802E-03 | 4.1402E-04 | -1.7088E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.886 | mm | 0.0155 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.0 deg | 2.9 | mm | 0.058 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
