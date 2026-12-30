# Miniature camera lens, 5 elements, 6.693 mm, f/3.01

- lens: US8804254B2/embodiment-5
- source: US8804254B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.693
- f_number: 3.01
- half_field_deg: 36.49
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens". It has 5 elements
and 10 aspheric surfaces. The focal length is 6.693 mm at f/3.01, with a half field of 36.49
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 450 from surface 1.
- Stop: 0.254 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.49 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.5966 | 2.0589 | 1.5346 / 56.16 | element 1, asphere |
| 2 | -3.1297 | 0.4087 | air | asphere |
| 3 | 5.8655 | 0.7924 | 1.634 / 23.9 | element 2, asphere |
| 4 | 2.3344 | 0.3575 | air | asphere |
| 5 | 6.5901 | 0.8856 | 1.5346 / 56.16 | element 3, asphere |
| 6 | -7.734 | 1.6752 | air | asphere |
| 7 | -2.6067 | 0.63 | 1.5346 / 56.16 | element 4, asphere |
| 8 | -1.715 | 0.1735 | air | asphere |
| 9 | -196.6536 | 1.785 | 1.5346 / 56.16 | element 5, asphere |
| 10 | 2.7 | 0.7 | air | asphere |
| 11 | infinity | 0.3 | 1.5167 / 64.19 |  |
| 12 | infinity | 0.8842 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.1042E-03 | 1.9145E-04 | -3.8951E-05 | 4.2948E-06 | 0 | 0 |
| 2 | -5.408 | 9.6983E-03 | -7.9283E-03 | 3.4219E-03 | -8.3443E-04 | 8.731E-05 | 0 |
| 3 | -9.2425 | 1.13E-02 | -5.2551E-03 | 1.2152E-03 | -1.842E-04 | 0 | 0 |
| 4 | -1.573 | -2.76E-02 | 1.28E-02 | -4.7722E-03 | 1.1276E-03 | -1.3477E-04 | 0 |
| 5 | 0 | -5.97E-03 | 2.3149E-03 | -4.0371E-05 | 6.8928E-05 | -2.0729E-05 | 0 |
| 6 | 0 | -1.9031E-04 | -7.7265E-04 | -4.6048E-04 | 1.76E-04 | -8.5075E-06 | 0 |
| 7 | 0.1569 | 2.91E-02 | -1.1831E-03 | -1.1022E-04 | 4.006E-05 | -4.927E-06 | 0 |
| 8 | -2.2085 | 2.1135E-03 | 1.4212E-03 | 4.8726E-05 | -4.0643E-05 | 1.6181E-06 | 1.63E-07 |
| 9 | -5608.824 | -1.64E-02 | 1.2493E-03 | -2.632E-05 | 0 | 0 | 0 |
| 10 | -9.3299 | -9.1806E-03 | 6.6049E-04 | -4.5003E-05 | 1.4986E-06 | -2.0502E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.693 | mm | 0.0268 | printed | lens table of Embodiment 5 in text.md |
| f_element1 | focal length of element 1 in air |  | 6.562 | mm | 0.0525 | printed | lens table of Embodiment 5 in text.md |
| f_element2 | focal length of element 2 in air |  | -6.624 | mm | 0.053 | printed | lens table of Embodiment 5 in text.md |
| f_element3 | focal length of element 3 in air |  | 6.774 | mm | 0.0542 | printed | lens table of Embodiment 5 in text.md |
| f_element4 | focal length of element 4 in air |  | 7.489 | mm | 0.0599 | printed | lens table of Embodiment 5 in text.md |
| f_element5 | focal length of element 5 in air |  | -4.945 | mm | 0.0396 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives the object at 450 mm; the printed image distance is the focus for that object.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated
  -6.69952). The patent means something else, or the number was misread.
