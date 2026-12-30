# Wide-angle lens, 6 elements, 0.71 mm, f/2.4

- lens: US10061101B2/embodiment-3
- source: US10061101B2
- example: Embodiment 3, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.71
- f_number: 2.4
- half_field_deg: 86
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Ultra-wide-angle lens
assembly". It has 6 elements and 11 aspheric surfaces. The focal length is 0.71 mm at f/2.4, with a
half field of 86 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 86.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 300 | 0.3666 | 1.544 / 56.11 | element 1 |
| 2 | 0.5432 | 0.3963 | air | asphere |
| 3 | 1.3598 | 0.3 | 1.544 / 56.11 | element 2, asphere |
| 4 | 0.7779 | 0.1283 | air | asphere |
| 5 | 0.8094 | 0.5799 | 1.636 / 23.78 | element 3, asphere |
| 6 | 3.8718 | 0.2253 | air | asphere |
| 7 | infinity | 0.0352 | air | stop in the patent, stop |
| 8 | 1.2622 | 0.6285 | 1.544 / 56.11 | 7 in the patent, element 4, asphere |
| 9 | -0.5978 | 0.045 | air | 8 in the patent, asphere |
| 10 | -0.6318 | 0.3 | 1.636 / 23.78 | 9 in the patent, element 5, asphere |
| 11 | -2.7575 | 0.09 | air | 10 in the patent, asphere |
| 12 | 0.9297 | 0.4387 | 1.544 / 56.11 | 11 in the patent, element 6, asphere |
| 13 | 6.1047 | 0.1 | air | 12 in the patent, asphere |
| 14 | infinity | 0.3 | 1.517 / 64.17 | 13 in the patent |
| 15 | infinity | 0.4603 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.4773 | -1.3411E-01 | 3.1053E-02 | -1.6828E-02 | -2.9281E-02 | 4.0705E-02 | 3.2771E-08 |
| 3 | 0 | -1.7619E-01 | -3.7491E-03 | -1.9761E-02 | 2.7758E-02 | -8.6189E-05 | 0 |
| 4 | -0.2283 | 5.5907E-01 | -1.1042E+00 | -4.7411E-01 | 1.7937E-01 | -5.7448E-06 | 0 |
| 5 | -0.4343 | 1.8223E-01 | -5.7944E-01 | -9.2563E-02 | 7.6351E-01 | 0 | 0 |
| 6 | -27.0356 | 2.2661E-01 | 1.0865E+00 | -4.1166E+00 | 1.4752E+01 | 0 | 0 |
| 8 | 0.6342 | -7.9294E-03 | -2.3526E+00 | 2.4617E+01 | -8.5124E+01 | 0 | 0 |
| 9 | -0.5923 | -6.2805E-01 | 1.6939E+00 | -6.8364E+00 | 3.1985E+01 | 0 | 0 |
| 10 | 0.0115 | -4.9216E-02 | -3.1238E+00 | 9.5958E+00 | 2.7631E+01 | 0 | 0 |
| 11 | 0 | -5.5555E-01 | 4.1482E-01 | -8.8094E-02 | 1.7699E+00 | 0 | 0 |
| 12 | -8.6483 | 7.8739E-02 | -5.9737E-01 | 2.058E-01 | -1.0726E-01 | 5.4105E-05 | 0 |
| 13 | -2.9345 | 3.6956E-01 | -9.3135E-01 | 6.3602E-01 | -2.0196E-01 | 3.6446E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.71 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |
| f_element1 | focal length of element 1 in air |  | -1.01 | mm | 0.00808 | printed | lens table of Embodiment 3 in text.md |
| f_element2 | focal length of element 2 in air |  | -4.1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_element3 | focal length of element 3 in air |  | 1.52 | mm | 0.0122 | printed | lens table of Embodiment 3 in text.md |
| f_element4 | focal length of element 4 in air |  | 0.85 | mm | 0.0068 | printed | lens table of Embodiment 3 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.38 | mm | 0.011 | printed | lens table of Embodiment 3 in text.md |
| f_element6 | focal length of element 6 in air |  | 1.97 | mm | 0.0158 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element1` (calculated
  -1.00077), `f_element3` (calculated 1.49868), `f_element5` (calculated -1.36346). The patent means
  something else, or the number was misread.
