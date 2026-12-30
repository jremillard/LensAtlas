# Miniature camera lens, 8 elements, 4.49 mm

- lens: US11460671B2/embodiment-10
- source: US11460671B2
- example: Embodiment 10, in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.49
- f_number: not given
- half_field_deg: 39.85
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Camera lens assembly".
It has 8 elements and 16 aspheric surfaces. The focal length is 4.49 mm, with a half field of 39.85
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 39.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1474 | 0.6957 | 1.55 / 64.1 | element 1, asphere |
| 2 | 4.8352 | 0.1 | air | asphere |
| 3 | 1.9672 | 0.2023 | 1.67 / 20.4 | element 2, asphere |
| 4 | 1.94 | 0.2111 | air | asphere |
| 5 | infinity | 0.1812 | air | stop in the patent, stop |
| 6 | -25.1232 | 0.3604 | 1.55 / 64.1 | 5 in the patent, element 3, asphere |
| 7 | -5.9012 | 0.1 | air | 6 in the patent, asphere |
| 8 | -64.8833 | 0.1976 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 18.8975 | 0.1 | air | 8 in the patent, asphere |
| 10 | 21.4299 | 0.3334 | 1.55 / 64.1 | 9 in the patent, element 5, asphere |
| 11 | -23.5723 | 0.4476 | air | 10 in the patent, asphere |
| 12 | -15.8216 | 0.6285 | 1.67 / 20.4 | 11 in the patent, element 6, asphere |
| 13 | -2.0793 | 0.1005 | air | 12 in the patent, asphere |
| 14 | -4.5411 | 0.3141 | 1.55 / 64.1 | 13 in the patent, element 7, asphere |
| 15 | -6.568 | 0.1462 | air | 14 in the patent, asphere |
| 16 | -6.974 | 0.4971 | 1.67 / 20.4 | 15 in the patent, element 8, asphere |
| 17 | 2.1123 | 0.8842 | air | 16 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0317 | 3.349E-03 | -1.8975E-02 | 4.8288E-02 | -7.1079E-02 | 6.4955E-02 | -3.7161E-02 | 1.2934E-02 | -2.5186E-03 | 2.1075E-04 |
| 2 | -99 | -2.2112E-02 | 2.6682E-02 | -1.3968E-02 | 3.0379E-03 | -1.943E-03 | 2.8701E-03 | -1.823E-03 | 5.5065E-04 | -6.8511E-05 |
| 3 | -3.5474 | -1.3148E-01 | 1.3939E-01 | -1.9207E-01 | 2.4951E-01 | -2.3558E-01 | 1.5255E-01 | -6.5103E-02 | 1.9194E-02 | -3.4181E-03 |
| 4 | -1.5904 | -7.6492E-02 | 9.4342E-02 | -4.473E-01 | 1.4755E+00 | -2.953E+00 | 3.7254E+00 | -2.8654E+00 | 1.2284E+00 | -2.2172E-01 |
| 6 | -99 | -1.0978E-02 | -2.1028E-01 | 1.0060E+00 | -3.2253E+00 | 6.5228E+00 | -8.3896E+00 | 6.6807E+00 | -3.0016E+00 | 5.8249E-01 |
| 7 | 24.3094 | 6.0813E-02 | -6.8049E-01 | 2.1648E+00 | -4.6282E+00 | 6.7594E+00 | -6.5986E+00 | 4.1286E+00 | -1.5021E+00 | 2.4259E-01 |
| 8 | 99 | 1.9943E-01 | -1.3797E+00 | 3.749E+00 | -6.7991E+00 | 8.217E+00 | -6.4144E+00 | 3.0615E+00 | -7.9394E-01 | 8.2985E-02 |
| 9 | 98.7066 | 2.9754E-01 | -1.3995E+00 | 3.2739E+00 | -5.0213E+00 | 5.0568E+00 | -3.3187E+00 | 1.3671E+00 | -3.1986E-01 | 3.2605E-02 |
| 10 | 99 | 2.0467E-01 | -8.0886E-01 | 1.7449E+00 | -2.3244E+00 | 2.0071E+00 | -1.1405E+00 | 4.161E-01 | -8.8762E-02 | 8.4134E-03 |
| 11 | 0.8322 | -1.1395E-03 | -1.2859E-01 | 1.6142E-01 | -6.5531E-02 | 7.7685E-03 | -1.5645E-02 | 2.054E-02 | -8.9237E-03 | 1.3177E-03 |
| 12 | 98.3945 | 3.9514E-02 | -1.0637E-01 | 1.0319E-01 | -9.5311E-02 | 6.3693E-02 | -2.7052E-02 | 7.3729E-03 | -1.4152E-03 | 1.662E-04 |
| 13 | -7.8118 | 6.0843E-02 | -1.6018E-01 | 1.9649E-01 | -1.6326E-01 | 8.2918E-02 | -2.3772E-02 | 3.4381E-03 | -1.6401E-04 | -6.1042E-06 |
| 14 | 2.4988 | 1.8072E-01 | -3.5537E-01 | 3.3637E-01 | -2.1392E-01 | 7.8408E-02 | -1.1963E-02 | -8.843E-04 | 5.0439E-04 | -4.4587E-05 |
| 15 | 1.2379 | 2.3995E-01 | -2.918E-01 | 1.9866E-01 | -9.6315E-02 | 3.3402E-02 | -7.8555E-03 | 1.1688E-03 | -9.8361E-05 | 3.5503E-06 |
| 16 | 2.0628 | 1.6458E-02 | -6.0754E-02 | 4.9329E-02 | -1.9708E-02 | 4.6188E-03 | -6.626E-04 | 5.7212E-05 | -2.7288E-06 | 5.5144E-08 |
| 17 | -12.5244 | -5.8665E-02 | 1.5719E-02 | -3.0401E-03 | 8.1089E-04 | -2.4196E-04 | 4.6047E-05 | -4.9599E-06 | 2.8235E-07 | -6.67E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.49 | mm | 0.018 | printed | lens table of Embodiment 10 in text.md |
| f_element1 | focal length of element 1 in air |  | 6.4 | mm | 0.0512 | printed | lens table of Embodiment 10 in text.md |
| f_element7 | focal length of element 7 in air |  | -28.2 | mm | 0.226 | printed | lens table of Embodiment 10 in text.md |
| f_element2 | focal length of element 2 in air |  | 100.23 | mm | 0.802 | printed | lens table of Embodiment 10 in text.md |
| f_element8 | focal length of element 8 in air |  | -2.3 | mm | 0.051 | printed | lens table of Embodiment 10 in text.md |
| f_element3 | focal length of element 3 in air |  | 13.87 | mm | 0.111 | printed | lens table of Embodiment 10 in text.md |
| f_element4 | focal length of element 4 in air |  | -21.22 | mm | 0.17 | printed | lens table of Embodiment 10 in text.md |
| f_element5 | focal length of element 5 in air |  | 20.38 | mm | 0.163 | printed | lens table of Embodiment 10 in text.md |
| f_element6 | focal length of element 6 in air |  | 3.41 | mm | 0.0273 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 4.44769),
  `f_element2` (calculated 105.557), `f_element8` (calculated -2.36781), `f_element4` (calculated
  -21.8226), `f_element6` (calculated 3.50862). The patent means something else, or the number was
  misread.
- The file had K one too low on every surface and no aspheric terms on surface 6 (S5 of the patent,
  printed as "55"). Both are corrected.
