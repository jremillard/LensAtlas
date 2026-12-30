# Miniature camera lens, 8 elements, 4.07 mm, f/1.73

- lens: US10976520B2/embodiment-10
- source: US10976520B2
- example: Embodiment 10, in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.07
- f_number: 1.73
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 8 elements and 16 aspheric surfaces. The focal length is 4.07 mm at f/1.73, with a
half field of 39.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.4755 | 0.25 | 1.64 / 23.8 | element 1, asphere |
| 2 | 67.2497 | 0.0544 | air | asphere |
| 3 | 1.9983 | 0.3513 | 1.55 / 56.1 | element 2, asphere |
| 4 | 1.9509 | 0.0897 | air | asphere |
| 5 | 2.2976 | 0.5268 | 1.55 / 56.1 | element 3, asphere |
| 6 | -12.8346 | 0.0435 | air | asphere |
| 7 | 8.5724 | 0.3168 | 1.67 / 20.4 | element 4, asphere |
| 8 | 3.1851 | 0.4636 | air | asphere |
| 9 | 9.6917 | 0.3725 | 1.65 / 23.5 | element 5, asphere |
| 10 | 8.4127 | 0.2894 | air | asphere |
| 11 | 5.5156 | 0.408 | 1.55 / 56.1 | element 6, asphere |
| 12 | 799.6898 | 0.1862 | air | asphere |
| 13 | 9.269 | 0.408 | 1.65 / 23.5 | element 7, asphere |
| 14 | 8.3201 | 0.1 | air | asphere |
| 15 | 1.4129 | 0.4717 | 1.55 / 56.1 | element 8, asphere |
| 16 | 1.0158 | 0.2809 | air | asphere |
| 17 | infinity | 0.21 | 1.52 / 64.2 | |
| 18 | infinity | 0.6756 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -178.5029 | 1.2972E-02 | -2.6497E-02 | -6.0451E-02 | 2.3476E-01 | -3.2664E-01 | 2.5032E-01 | -1.1151E-01 |
| 2 | 93.9283 | 7.3501E-02 | -2.9354E-01 | 5.1065E-01 | -4.6812E-01 | 1.9704E-01 | 2.5036E-02 | -6.6396E-02 |
| 3 | -15.4408 | 2.5372E-01 | -6.1523E-01 | 1.0006E+00 | -1.0871E+00 | 7.3711E-01 | -3.0728E-01 | 7.6628E-02 |
| 4 | -16.3113 | 7.9193E-02 | -3.4104E-01 | 3.6969E-01 | -2.9686E-01 | 2.4928E-01 | -1.5639E-01 | 5.7562E-02 |
| 5 | -16.9256 | 2.5356E-02 | -1.7132E-01 | 1.4746E-01 | -1.8032E-01 | 3.7209E-01 | -3.6509E-01 | 1.7063E-01 |
| 6 | 78.0213 | -1.1565E-01 | 2.0086E-01 | -3.7970E-01 | 5.0151E-01 | -4.1305E-01 | 2.0530E-01 | -5.9591E-02 |
| 7 | 40.8274 | -1.0359E-01 | 1.7685E-01 | -2.7961E-01 | 2.3013E-01 | 2.9488E-04 | -1.8871E-01 | 1.7745E-01 |
| 8 | -17.4010 | 4.9278E-02 | -1.4961E-02 | -1.2326E-02 | 3.9778E-02 | -9.6895E-02 | 1.6010E-01 | -1.3570E-01 |
| 9 | -94.4315 | -6.0144E-02 | 9.0133E-02 | -2.2371E-01 | 3.9423E-01 | -4.3935E-01 | 2.9848E-01 | -1.1802E-01 |
| 10 | -0.7097 | -1.0172E-01 | 8.5335E-02 | -1.5800E-01 | 1.7715E-01 | -1.0482E-01 | 2.2535E-02 | 7.1167E-03 |
| 11 | -37.3823 | -1.7438E-02 | 1.1562E-01 | -2.5074E-01 | 2.5363E-01 | -1.7508E-01 | 8.5041E-02 | -2.8236E-02 |
| 12 | 99.0000 | -8.9633E-03 | 6.7182E-02 | -1.2894E-01 | 8.9728E-02 | -3.5408E-02 | 8.8093E-03 | -1.3722E-03 |
| 13 | -28.1256 | 1.6616E-01 | -2.9294E-01 | 2.6772E-01 | -2.1156E-01 | 1.1662E-01 | -4.0166E-02 | 8.2981E-03 |
| 14 | -49.0033 | 1.1786E-01 | -1.4144E-01 | 5.4122E-02 | -9.3723E-03 | 1.9110E-04 | 2.5544E-04 | -5.3462E-05 |
| 15 | -6.5271 | -1.8740E-01 | 4.2442E-02 | 4.5537E-03 | -2.9083E-03 | 2.7272E-04 | 4.2136E-05 | -1.1167E-05 |
| 16 | -3.8796 | -1.4171E-01 | 6.4567E-02 | -2.0532E-02 | 4.8460E-03 | -8.3611E-04 | 9.9359E-05 | -7.5022E-06 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 2.7085E-02 | -2.7763E-03 |
| 2 | 2.7520E-02 | -3.9291E-03 |
| 3 | -1.0495E-02 | 6.0773E-04 |
| 4 | -1.1041E-02 | 8.5561E-04 |
| 5 | -3.7903E-02 | 3.2041E-03 |
| 6 | 9.2918E-03 | -6.0176E-04 |
| 7 | -7.0671E-02 | 1.0647E-02 |
| 8 | 5.6930E-02 | -9.3069E-03 |
| 9 | 2.4790E-02 | -2.1335E-03 |
| 10 | -4.3970E-03 | 5.9749E-04 |
| 11 | 5.6763E-03 | -5.0337E-04 |
| 12 | 1.2171E-04 | -4.6565E-06 |
| 13 | -9.4561E-04 | 4.5820E-05 |
| 14 | 4.7219E-06 | -1.6119E-07 |
| 15 | 9.0020E-07 | -2.5741E-08 |
| 16 | 3.1775E-07 | -5.6740E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.07 | mm | 0.0163 | printed | lens table of Embodiment 10 in text.md |
| f_element1 | focal length of element 1 in air |  | 86.81 | mm | 0.694 | printed | lens table of Embodiment 10 in text.md |
| f_element7 | focal length of element 7 in air |  | -151.56 | mm | 1.21 | printed | lens table of Embodiment 10 in text.md |
| f_element2 | focal length of element 2 in air |  | 92.89 | mm | 0.743 | printed | lens table of Embodiment 10 in text.md |
| f_element8 | focal length of element 8 in air |  | -11.4 | mm | 0.0912 | printed | lens table of Embodiment 10 in text.md |
| f_element3 | focal length of element 3 in air |  | 3.61 | mm | 0.0289 | printed | lens table of Embodiment 10 in text.md |
| f_element4 | focal length of element 4 in air |  | -7.78 | mm | 0.0622 | printed | lens table of Embodiment 10 in text.md |
| f_element5 | focal length of element 5 in air |  | -111.57 | mm | 0.893 | printed | lens table of Embodiment 10 in text.md |
| f_element6 | focal length of element 6 in air |  | 10.16 | mm | 0.0813 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 4.04715),
  `f_element2` (calculated 91.7503). The patent means something else, or the number was misread.
