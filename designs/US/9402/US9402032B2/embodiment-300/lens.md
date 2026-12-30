# Miniature camera lens, 5 elements, 6.84 mm, f/2.8

- lens: US9402032B2/embodiment-300
- source: US9402032B2
- example: Embodiment 300, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.84
- f_number: 2.8
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Corephotonics Ltd. from the patent "Miniature telephoto lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 6.84 mm at f/2.8, with a half field
of 22 degrees.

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
- Half field: 22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.38 | air |  |
| 2 | 1.5127 | 0.919 | 1.5148 / 63.1 | element 1, asphere |
| 3 | -13.3831 | 0.029 | air | asphere |
| 4 | 8.4411 | 0.254 | 1.63549 / 23.91 | element 2, asphere |
| 5 | 2.6181 | 0.426 | air | asphere |
| 6 | -17.9618 | 0.265 | 1.5345 / 57.09 | element 3, asphere |
| 7 | 4.5841 | 1.998 | air | asphere |
| 8 | -2.8827 | 0.514 | 1.63549 / 23.91 | element 4, asphere |
| 9 | -1.9771 | 0.121 | air | asphere |
| 10 | -1.8665 | 0.431 | 1.5345 / 57.09 | element 5, asphere |
| 11 | -6.367 | 0.538 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 13 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.534 | 1.3253E-02 | 2.3699E-02 | -2.8501E-02 | 1.7853E-02 | -4.0314E-03 |
| 3 | -13.473 | 3.0077E-02 | 4.7972E-03 | 1.4475E-02 | -1.849E-02 | 4.3565E-03 |
| 4 | -10.132 | 7.0372E-04 | 1.1328E-01 | 1.2346E-03 | -4.2655E-02 | 8.8625E-03 |
| 5 | 5.18 | -1.921E-03 | 2.3799E-01 | -8.8055E-02 | 2.1447E-01 | -1.2702E-01 |
| 6 | 0 | 2.678E-01 | 1.8129E-02 | -1.7323E-02 | 3.7372E-02 | -2.1356E-02 |
| 7 | 10.037 | 2.766E-01 | -1.0291E-02 | -6.0955E-02 | 7.5235E-02 | -1.6521E-02 |
| 8 | 1.703 | 2.6462E-02 | -1.2633E-02 | -4.7724E-04 | -3.2762E-03 | 1.6551E-03 |
| 9 | -1.456 | 5.7704E-03 | -1.8826E-02 | 5.1593E-03 | -2.9999E-03 | 8.0685E-04 |
| 10 | -6.511 | -2.1699E-01 | 1.3692E-01 | -4.2629E-02 | 6.8371E-03 | -4.1415E-04 |
| 11 | 0 | -1.512E-01 | 8.6614E-02 | -2.3324E-02 | 2.7361E-03 | -1.1236E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.84 | mm | 0.0274 | printed | lens table of Embodiment 300 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.687 | mm | 0.0215 | printed | lens table of Embodiment 300 in text.md |
| f_element2 | focal length of element 2 in air |  | -6.016 | mm | 0.0481 | printed | lens table of Embodiment 300 in text.md |
| f_element3 | focal length of element 3 in air |  | -6.777 | mm | 0.0542 | printed | lens table of Embodiment 300 in text.md |
| f_element4 | focal length of element 4 in air |  | 8.026 | mm | 0.0642 | printed | lens table of Embodiment 300 in text.md |
| f_element5 | focal length of element 5 in air |  | -5.09 | mm | 0.0407 | printed | lens table of Embodiment 300 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated
  -6.0751), `f_element4` (calculated 8.11392). The patent means something else, or the number was
  misread.
