# Miniature camera lens, 4 elements, 2.84 mm

- lens: US11175478B2/table-25
- source: US11175478B2
- example: Table 25, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.84
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging system
having lenses of −+−+ refractive powers". It has 4 elements and 9 aspheric surfaces. The focal
length is 2.84 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: 0.325 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6963 | 0.4311 | 1.62 / 23.5 | element 1, asphere |
| 2 | 1.1858 | 0.0817 | air | asphere |
| 3 | 0.7807 | 0.4055 | 1.53 / 55.8 | element 2, asphere |
| 4 | 1.3441 | 0.6136 | air | asphere |
| 5 | 16.3851 | 0.3633 | 1.53 / 55.8 | element 3, asphere |
| 6 | 1.4746 | 0.1863 | air | asphere |
| 7 | 0.7459 | 0.8842 | 1.53 / 55.8 | element 4, asphere |
| 8 | 2.2689 | 0.2695 | air | asphere |
| 9 | infinity | 0.21 | 1.52 / 64.2 | asphere |
| 10 | infinity | 0.5548 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.2427 | -8.6268E-03 | 1.8135E-01 | -4.1026E-01 | 6.5354E-01 | -6.596E-01 | 3.5488E-01 | -7.9136E-02 |
| 2 | -10.3853 | -2.0621E-01 | 4.4886E-01 | -7.4496E-01 | 6.4797E-01 | -2.9165E-01 | 5.5565E-02 | -1.0031E-03 |
| 3 | -2.7687 | -3.1357E-01 | 1.0089E+00 | -2.5547E+00 | 2.9801E+00 | -1.8227E+00 | 6.116E-01 | -9.1488E-02 |
| 4 | -3.152 | 2.8119E-01 | -6.1026E-01 | 6.1193E-01 | -8.0047E-01 | 1.0123E+00 | -6.644E-01 | 1.6767E-01 |
| 5 | -99 | -4.7619E-01 | 1.7026E+00 | -3.9065E+00 | 5.2315E+00 | -4.1411E+00 | 1.7975E+00 | -3.3525E-01 |
| 6 | -42.0643 | -9.4663E-01 | 2.3214E+00 | -4.3221E+00 | 5.0489E+00 | -3.4822E+00 | 1.2961E+00 | -1.9721E-01 |
| 7 | -5.8222 | 1.6782E-02 | -1.3917E-01 | 4.3572E-02 | 3.232E-02 | -2.3334E-02 | 5.3079E-03 | -4.1906E-04 |
| 8 | -24.2922 | 2.9019E-01 | -5.0161E-01 | 3.8861E-01 | -1.8595E-01 | 5.4264E-02 | -8.684E-03 | 5.7636E-04 |
| 9 | 0 | 1.58E+00 | 1.37E+00 | 1.39E+00 | 1.37E+00 | 1.39E+00 | 1.34E+00 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.84 | mm | 0.0114 | printed | lens table of Table 25 in text.md |
| f_element1 | focal length of element 1 in air |  | -9.43 | mm | 0.0754 | printed | lens table of Table 25 in text.md |
| f_element2 | focal length of element 2 in air |  | 2.84 | mm | 0.0227 | printed | lens table of Table 25 in text.md |
| f_element3 | focal length of element 3 in air |  | -3.11 | mm | 0.0249 | printed | lens table of Table 25 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.76 | mm | 0.0141 | printed | lens table of Table 25 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 2.81858),
  `f_element2` (calculated 2.81287), `f_element3` (calculated -3.08345), `f_element4` (calculated
  1.74557). The patent means something else, or the number was misread.
