# Miniature camera lens, 7 elements, 2.05 mm

- lens: US11940600B2/example-8
- source: US11940600B2
- example: Example 8, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.05
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Camera lens assembly".
It has 7 elements and 14 aspheric surfaces. The focal length is 2.05 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.918 | 0.3117 | 1.54 / 55.9 | element 1, asphere |
| 2 | -32.2324 | 0.2723 | air | asphere |
| 3 | 1.9296 | 0.3578 | 1.64 / 23.5 | element 2, asphere |
| 4 | 2.7305 | 0.1885 | air | asphere |
| 5 | infinity | 0.0328 | air | stop in the patent, stop |
| 6 | 3.2597 | 0.6243 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -2.3461 | 0.078 | air | 6 in the patent, asphere |
| 8 | -13.8655 | 0.24 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 3.6035 | 0.024 | air | 8 in the patent, asphere |
| 10 | 10.0292 | 0.331 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -6.9339 | 0.0243 | air | 10 in the patent, asphere |
| 12 | -9.5622 | 0.5955 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | -1.3727 | 0.2452 | air | 12 in the patent, asphere |
| 14 | 1.0579 | 0.438 | 1.54 / 55.9 | 13 in the patent, element 7, asphere |
| 15 | 0.6615 | 0.5315 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.522 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -24.1318 | 3.5502E-01 | -4.2623E-01 | 3.9414E-01 | -2.6591E-01 | 1.1711E-01 | -3.0078E-02 | 3.3903E-03 |
| 2 | 24.9221 | 9.4731E-01 | -1.3735E+00 | 1.799E+00 | -1.4321E+00 | -2.2334E-01 | 9.1601E-01 | -3.3081E-01 |
| 3 | 1.8549 | 1.8576E-01 | -5.7219E-01 | 1.34E+00 | -2.6698E+00 | 2.8305E+00 | -1.9506E+00 | 1.1705E+00 |
| 4 | 4.6005 | 1.8565E-01 | -6.6751E-01 | 7.5607E+00 | -4.6262E+01 | 1.6706E+02 | -3.2038E+02 | 2.6726E+02 |
| 6 | 3.148 | 7.1881E-02 | -8.9891E-01 | 1.3639E+01 | -1.306E+02 | 7.6202E+02 | -2.7649E+03 | 6.0688E+03 |
| 7 | 4.4505 | -4.3208E-01 | -1.8727E-01 | 6.7953E+00 | -5.5858E+01 | 2.4296E+02 | -6.349E+02 | 1.0151E+03 |
| 8 | -99 | -8.8762E-01 | 2.2133E+00 | -1.2772E+01 | 6.5292E+01 | -2.4754E+02 | 6.2837E+02 | -9.6784E+02 |
| 9 | -43.0028 | -7.1122E-01 | 3.4232E+00 | -1.438E+01 | 4.0289E+01 | -7.4455E+01 | 9.1568E+01 | -7.192E+01 |
| 10 | -66.1134 | -3.583E-01 | 3.0803E+00 | -1.4844E+01 | 4.2917E+01 | -7.888E+01 | 9.3667E+01 | -6.9713E+01 |
| 11 | -6.9718 | -8.5675E-03 | 1.0074E+00 | -6.6225E+00 | 2.1392E+01 | -4.0071E+01 | 4.526E+01 | -3.0366E+01 |
| 12 | -3.6944 | -6.7943E-02 | 8.4312E-01 | -5.3868E+00 | 1.7825E+01 | -3.3412E+01 | 3.7124E+01 | -2.4205E+01 |
| 13 | -0.2103 | -3.6798E-01 | 1.712E+00 | -4.5556E+00 | 8.4603E+00 | -1.0249E+01 | 7.9575E+00 | -3.7737E+00 |
| 14 | -8.2936 | -3.7079E-01 | 3.4604E-01 | -2.631E-01 | 2.0973E-02 | 1.9319E-01 | -2.3152E-01 | 1.292E-01 |
| 15 | -3.3533 | -2.156E-01 | 2.1282E-01 | -1.6091E-01 | 8.5456E-02 | -3.1247E-02 | 7.6511E-03 | -1.193E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 6 | -7.3806E+03 | 3.8276E+03 |
| 7 | -9.2031E+02 | 3.6285E+02 |
| 8 | 8.1326E+02 | -2.8599E+02 |
| 9 | 3.2426E+01 | -6.3214E+00 |
| 10 | 2.9564E+01 | -5.4532E+00 |
| 11 | 1.1142E+01 | -1.7223E+00 |
| 12 | 8.5302E+00 | -1.2488E+00 |
| 13 | 9.7963E-01 | -1.0465E-01 |
| 14 | -3.527E-02 | 3.7546E-03 |
| 15 | 1.0669E-04 | -4.1567E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.05 | mm | 0.0082 | printed | lens table of Example 8 in text.md |
| f_element1 | focal length of element 1 in air |  | -3.81 | mm | 0.0305 | printed | lens table of Example 8 in text.md |
| f_element2 | focal length of element 2 in air |  | 8.68 | mm | 0.0694 | printed | lens table of Example 8 in text.md |
| f_element3 | focal length of element 3 in air |  | 2.6 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_element4 | focal length of element 4 in air |  | -4.27 | mm | 0.0342 | printed | lens table of Example 8 in text.md |
| f_element5 | focal length of element 5 in air |  | 7.56 | mm | 0.0605 | printed | lens table of Example 8 in text.md |
| f_element6 | focal length of element 6 in air |  | 2.86 | mm | 0.0229 | printed | lens table of Example 8 in text.md |
| f_element7 | focal length of element 7 in air |  | -5.36 | mm | 0.0429 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 2.03159),
  `f_element2` (calculated 8.75301). The patent means something else, or the number was misread.
