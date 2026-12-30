# Miniature camera lens, 7 elements, 4.22 mm

- lens: US11953655B2/example-7
- source: US11953655B2
- example: Example 7, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.22
- f_number: not given
- half_field_deg: 40.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 4.22 mm, with a half field of 40.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.6046 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.3514 | 0.746 | 1.81 / 46.6 | element 1, asphere |
| 2 | 6.809 | 0.04 | air | asphere |
| 3 | 3.3874 | 0.24 | 1.67 / 20.4 | element 2, asphere |
| 4 | 1.7485 | 0.1847 | air | asphere |
| 5 | 3.8013 | 0.507 | 1.55 / 56.1 | element 3, asphere |
| 6 | 17.6789 | 0.3709 | air | asphere |
| 7 | 85.486 | 0.3859 | 1.55 / 56.1 | element 4, asphere |
| 8 | 23.375 | 0.205 | air | asphere |
| 9 | 4.1818 | 0.25 | 1.67 / 20.4 | element 5, asphere |
| 10 | 3.3149 | 0.2256 | air | asphere |
| 11 | 3.2388 | 0.5958 | 1.55 / 56.1 | element 6, asphere |
| 12 | -5.173 | 0.3692 | air | asphere |
| 13 | 400 | 0.3169 | 1.54 / 55.8 | element 7, asphere |
| 14 | 2.0355 | 0.368 | air | asphere |
| 15 | infinity | 0.11 | 1.52 / 64.2 |  |
| 16 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0581 | -3.862E-03 | 1.2485E-02 | -3.4354E-02 | 5.3163E-02 | -5.0271E-02 | 2.9293E-02 | -1.0277E-02 |
| 2 | -1.0416 | -3.3204E-02 | 1.5701E-01 | -2.6661E-01 | 2.6186E-01 | -1.594E-01 | 5.8974E-02 | -1.2069E-02 |
| 3 | 0.4118 | -1.2805E-01 | 3.4091E-01 | -5.5346E-01 | 5.4138E-01 | -3.3079E-01 | 1.1971E-01 | -2.1498E-02 |
| 4 | 0.0449 | -1.1064E-01 | 1.7561E-01 | -2.0926E-01 | 8.6432E-02 | 9.3182E-02 | -1.5982E-01 | 1.0044E-01 |
| 5 | 1.0135 | -1.4441E-02 | 5.2202E-02 | -5.7793E-02 | 7.0695E-02 | -5.3826E-02 | 3.2182E-02 | -1.4358E-02 |
| 6 | 25 | -1.7059E-02 | 4.8793E-03 | 2.0538E-02 | -4.6205E-02 | 9.027E-02 | -9.8233E-02 | 6.4125E-02 |
| 7 | -99 | -8.0017E-02 | 5.5015E-02 | -2.1957E-01 | 3.876E-01 | -4.1761E-01 | 2.6785E-01 | -8.7517E-02 |
| 8 | -44.4561 | -1.1785E-01 | 6.878E-02 | -5.1143E-02 | -1.1054E-01 | 2.2791E-01 | -1.8564E-01 | 8.2781E-02 |
| 9 | -80.4026 | -9.4637E-02 | -3.2561E-02 | 3.3842E-01 | -6.1116E-01 | 5.3053E-01 | -2.5566E-01 | 6.9356E-02 |
| 10 | -55.6175 | -7.1666E-02 | -2.26E-01 | 6.5958E-01 | -8.4728E-01 | 6.2068E-01 | -2.742E-01 | 7.2207E-02 |
| 11 | -33.8418 | 1.1962E-01 | -3.5082E-01 | 4.3115E-01 | -3.2735E-01 | 1.5933E-01 | -5.0006E-02 | 9.6406E-03 |
| 12 | -11.4835 | 1.5611E-01 | -2.37E-01 | 1.6504E-01 | -6.1685E-02 | 1.1377E-02 | -3.3469E-04 | -2.479E-04 |
| 13 | -99 | -1.2048E-01 | -1.0318E-01 | 1.2583E-01 | -5.3238E-02 | 1.2275E-02 | -1.6854E-03 | 1.3715E-04 |
| 14 | -0.5335 | -2.1294E-01 | 6.6166E-02 | -9.4191E-03 | -1.3946E-03 | 9.3448E-04 | -2.1069E-04 | 2.627E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.9923E-03 | -1.6444E-04 |
| 2 | 1.0058E-03 | 1.1331E-05 |
| 3 | 5.8476E-04 | 2.4313E-04 |
| 4 | -3.1194E-02 | 4.0294E-03 |
| 5 | 3.6207E-03 | -2.9982E-04 |
| 6 | -2.1896E-02 | 3.1756E-03 |
| 7 | 7.0389E-03 | 1.9382E-03 |
| 8 | -2.0441E-02 | 2.2277E-03 |
| 9 | -9.9151E-03 | 5.8792E-04 |
| 10 | -1.0437E-02 | 6.3713E-04 |
| 11 | -1.0181E-03 | 4.4253E-05 |
| 12 | 4.1438E-05 | -2.1036E-06 |
| 13 | -6.0681E-06 | 1.1086E-07 |
| 14 | -1.746E-06 | 4.7295E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.22 | mm | 0.0169 | printed | lens table of Example 7 in text.md |
| f_element1 | focal length of element 1 in air |  | 4.14 | mm | 0.0331 | printed | lens table of Example 7 in text.md |
| f_element7 | focal length of element 7 in air |  | -3.81 | mm | 0.0305 | printed | lens table of Example 7 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.75 | mm | 0.046 | printed | lens table of Example 7 in text.md |
| f_element3 | focal length of element 3 in air |  | 8.75 | mm | 0.07 | printed | lens table of Example 7 in text.md |
| f_element4 | focal length of element 4 in air |  | -59 | mm | 0.472 | printed | lens table of Example 7 in text.md |
| f_element5 | focal length of element 5 in air |  | -27.08 | mm | 0.217 | printed | lens table of Example 7 in text.md |
| f_element6 | focal length of element 6 in air |  | 3.74 | mm | 0.0299 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 4.19391). The
  patent means something else, or the number was misread.
