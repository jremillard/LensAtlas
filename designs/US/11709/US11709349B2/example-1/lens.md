# Miniature camera lens, 6 elements, 6.01 mm

- lens: US11709349B2/example-1
- source: US11709349B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.01
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 6.01 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5469 | air | 0 in the patent, stop |
| 2 | 1.5496 | 0.942 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -9.7247 | 0.03 | air | 2 in the patent, asphere |
| 4 | 125.3441 | 0.23 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 3.5274 | 0.3643 | air | 4 in the patent, asphere |
| 6 | 7.7106 | 0.2484 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 3.5599 | 0.4259 | air | 6 in the patent, asphere |
| 8 | -8.6927 | 0.3355 | 1.65 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | -3.7218 | 0.1257 | air | 8 in the patent, asphere |
| 10 | -2.254 | 0.23 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -7.4377 | 0.9493 | air | 10 in the patent, asphere |
| 12 | -3.1966 | 0.7621 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | -7.1889 | 0.257 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.4 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.0535 | -7.14E-03 | -5.63E-03 | 8.55E-04 | -2.09E-03 | -3.4E-04 |
| 3 | 5 | 4.4009E-02 | -2.439E-02 | 4.652E-03 | 7.854E-03 | -3.98E-03 |
| 4 | 5 | 4.8091E-02 | 2.453E-03 | -3.806E-02 | 5.5701E-02 | -2.582E-02 |
| 5 | 5 | 3.3611E-02 | 6.9284E-02 | -1.6039E-01 | 2.5321E-01 | -1.5056E-01 |
| 6 | -2.5496 | 9.3483E-02 | 2.6805E-02 | 1.4567E-02 | 5.012E-02 | 7.668E-03 |
| 7 | -0.7669 | 4.3082E-02 | 2.6508E-02 | -9.869E-02 | 1.6095E-01 | -5.1E-11 |
| 8 | 5 | -1.8306E-01 | -1.4385E-01 | -1.3446E-01 | -5.32E-02 | 1.48E-09 |
| 9 | 5 | -1.3237E-01 | -8.028E-02 | 2.0739E-02 | -3.492E-02 | 4.3565E-02 |
| 10 | 3.2799 | 5.9025E-02 | 1.884E-02 | -7.25E-03 | 7.23E-04 | -2.1E-05 |
| 11 | -99 | 4.9976E-02 | 4.5438E-02 | -8.55E-02 | 4.0896E-02 | -7.18E-03 |
| 12 | -19.2625 | -8.021E-02 | 3.75E-02 | -5.94E-03 | 2.68E-04 | 1.78E-05 |
| 13 | -12.584 | -4.626E-02 | -4.85E-03 | 6.506E-03 | -2.01E-03 | 2.14E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.01 | mm | 0.14 | printed | lens table of Example 1 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.52 | mm | 0.0202 | printed | lens table of Example 1 in text.md |
| f_element6 | focal length of element 6 in air |  | -11.29 | mm | 0.0903 | printed | lens table of Example 1 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.44 | mm | 0.0435 | printed | lens table of Example 1 in text.md |
| f_element3 | focal length of element 3 in air |  | -12.36 | mm | 0.0989 | printed | lens table of Example 1 in text.md |
| f_element4 | focal length of element 4 in air |  | 9.81 | mm | 0.0785 | printed | lens table of Example 1 in text.md |
| f_element5 | focal length of element 5 in air |  | -6.01 | mm | 0.0481 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 5.909 mm and the patent prints 6.01. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
