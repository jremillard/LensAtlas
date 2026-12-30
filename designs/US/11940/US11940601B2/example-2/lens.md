# Wide-angle lens, 7 elements, 1.64 mm

- lens: US11940601B2/example-2
- source: US11940601B2
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.64
- f_number: not given
- half_field_deg: 77.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 7 elements and 12 aspheric surfaces. The focal length is 1.64 mm, with a half
field of 77.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 77.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.1556 | 0.503 | 1.54 / 55.7 | element 1, asphere |
| 2 | 5.1071 | 0.6712 | air | asphere |
| 3 | 2.8006 | 0.4514 | 1.54 / 55.7 | element 2, asphere |
| 4 | 1.2872 | 0.9123 | air | asphere |
| 5 | 4.742 | 0.9516 | 1.73 / 28.3 | element 3 |
| 6 | -9.6752 | 0.5166 | air |  |
| 7 | infinity | 0 | air | stop in the patent, stop |
| 8 | 2.4771 | 0.6186 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -2.0825 | 0.025 | air | 8 in the patent, asphere |
| 10 | -5.9454 | 0.28 | 1.68 / 19.2 | 9 in the patent, element 5, asphere |
| 11 | 4.0195 | 0.0925 | air | 10 in the patent, asphere |
| 12 | 2.9686 | 0.4973 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | -3.9025 | 0.5636 | air | 12 in the patent, asphere |
| 14 | 2.5936 | 0.4 | 1.54 / 55.7 | 13 in the patent, element 7, asphere |
| 15 | 1.1336 | 0.1669 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.64 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.4649E-02 | -8.9635E-04 | 3.3009E-05 | -4.0556E-07 | 0 | 0 | 0 |
| 2 | 0.9101 | 1.0704E-02 | 6.3441E-04 | 5.1263E-04 | 0 | 0 | 0 | 0 |
| 3 | -1.3163 | 3.805E-02 | -3.7217E-02 | 7.8241E-03 | -5.3307E-04 | 0 | 0 | 0 |
| 4 | -0.274 | 7.3138E-02 | -3.5388E-02 | -2.6454E-02 | 8.6305E-03 | 0 | 0 | 0 |
| 8 | -21.6791 | 2.8202E-02 | 1.8787E-01 | -7.476E+00 | 4.5975E+01 | -1.6307E+02 | 2.9983E+02 | -2.3539E+02 |
| 9 | 4.4615 | -5.7844E-01 | -6.9823E-01 | 1.4606E+01 | -6.6357E+01 | 1.487E+02 | -1.7063E+02 | 7.8081E+01 |
| 10 | 43.7313 | -3.1518E-01 | -9.5931E-01 | 1.3985E+01 | -5.6141E+01 | 1.1669E+02 | -1.2625E+02 | 5.613E+01 |
| 11 | -57.1036 | 1.023E-01 | -6.3023E-01 | 3.1015E+00 | -7.2856E+00 | 9.9071E+00 | -7.5936E+00 | 2.4839E+00 |
| 12 | -48.7334 | -1.8199E-02 | -2.4063E-01 | 3.4845E-01 | -9.1264E-02 | 0 | 0 | 0 |
| 13 | 7.6586 | -1.5648E-01 | 3.5121E-01 | -7.3299E-01 | 9.607E-01 | -7.1893E-01 | 3.9727E-01 | -7.6733E-02 |
| 14 | -33.0938 | -4.7862E-01 | -9.5667E-02 | 1.0771E+00 | -1.8335E+00 | 1.4897E+00 | -5.6898E-01 | 8.2315E-02 |
| 15 | -0.5362 | -7.6124E-01 | 7.7023E-01 | -6.7949E-01 | 4.1116E-01 | -1.6382E-01 | 3.7974E-02 | -3.8958E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.64 | mm | 0.00656 | printed | lens table of Example 2 in text.md |
| f_element1 | focal length of element 1 in air |  | -5.47 | mm | 0.0438 | printed | lens table of Example 2 in text.md |
| f_element2 | focal length of element 2 in air |  | -4.95 | mm | 0.0396 | printed | lens table of Example 2 in text.md |
| f_element3 | focal length of element 3 in air |  | 4.46 | mm | 0.0357 | printed | lens table of Example 2 in text.md |
| f_element4 | focal length of element 4 in air |  | 2.17 | mm | 0.0174 | printed | lens table of Example 2 in text.md |
| f_element5 | focal length of element 5 in air |  | -3.49 | mm | 0.0279 | printed | lens table of Example 2 in text.md |
| f_element6 | focal length of element 6 in air |  | 3.17 | mm | 0.0254 | printed | lens table of Example 2 in text.md |
| f_element7 | focal length of element 7 in air |  | -4.15 | mm | 0.0332 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.62538). The
  patent means something else, or the number was misread.
