# Miniature camera lens, 8 elements, 4.56 mm, f/1.68

- lens: US12124007B2/embodiment-8
- source: US12124007B2
- example: Embodiment 8, in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.56
- f_number: 1.68
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens".
It has 8 elements and 16 aspheric surfaces. The focal length is 4.56 mm at f/1.68, with a half field
of 40.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5543 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8073 | 0.7963 | 1.54 / 56.11 | element 1, asphere |
| 2 | 7.4951 | 0.0924 | air | asphere |
| 3 | 9.8432 | 0.25 | 1.64 / 23.53 | element 2, asphere |
| 4 | 4.1365 | 0.1051 | air | asphere |
| 5 | 4.1156 | 0.2517 | 1.68 / 19.25 | element 3, asphere |
| 6 | 3.9539 | 0.1921 | air | asphere |
| 7 | 14.4964 | 0.5574 | 1.55 / 56.11 | element 4, asphere |
| 8 | -12.1855 | 0.405 | air | asphere |
| 9 | -123.6643 | 0.3954 | 1.64 / 23.53 | element 5, asphere |
| 10 | -200.9093 | 0.1667 | air | asphere |
| 11 | 9.0345 | 0.4334 | 1.68 / 19.25 | element 6, asphere |
| 12 | 8.7429 | 0.2875 | air | asphere |
| 13 | 3.0437 | 0.4736 | 1.54 / 55.87 | element 7, asphere |
| 14 | 2.012 | 0.2078 | air | asphere |
| 15 | 20.1463 | 0.3 | 1.68 / 19.25 | element 8, asphere |
| 16 | 5.6988 | 0.276 | air | asphere |
| 17 | infinity | 0.21 | 1.52 / 64.17 |  |
| 18 | infinity | 0.0989 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.0229 | 1.1489E-03 | -1.9246E-02 | 6.8031E-02 | -1.4288E-01 | 1.8136E-01 | -1.4351E-01 | 6.8932E-02 |
| 2 | -12.6964 | -2.1835E-02 | 6.1607E-04 | -3.5037E-03 | 3.6967E-02 | -6.2914E-02 | 5.13E-02 | -2.2213E-02 |
| 3 | -82.8316 | -1.2747E-02 | 6.0575E-04 | 3.6981E-02 | -6.5007E-02 | 9.8935E-02 | -1.1228E-01 | 7.9793E-02 |
| 4 | -4.5692 | -6.5113E-03 | 1.7261E-03 | -8.5706E-03 | 5.3778E-02 | -1.3416E-01 | 1.5364E-01 | -1.0144E-01 |
| 5 | -3.5763 | -5.4787E-02 | -2.5212E-02 | 7.1067E-02 | -2.7648E-01 | 6.1987E-01 | -8.2887E-01 | 6.5387E-01 |
| 6 | -1.3189 | -4.0816E-02 | 3.3249E-02 | -2.1736E-01 | 7.685E-01 | -1.618E+00 | 2.1327E+00 | -1.6879E+00 |
| 7 | 99 | -3.034E-02 | 8.2779E-03 | -5.9099E-02 | 9.9856E-02 | -7.4634E-02 | -5.0494E-02 | 1.4097E-01 |
| 8 | -10.0907 | -3.3768E-02 | -5.3227E-03 | -5.0467E-03 | -5.4231E-03 | 2.1888E-02 | -3.576E-02 | 2.9515E-02 |
| 9 | 99 | -3.5316E-02 | 4.6405E-03 | -1.4013E-01 | 3.6019E-01 | -4.8627E-01 | 3.77E-01 | -1.7002E-01 |
| 10 | -99 | 4.8682E-03 | -1.1769E-01 | 1.2953E-01 | -8.2839E-02 | 2.8467E-02 | -3.3729E-03 | -6.7206E-04 |
| 11 | -99 | 5.5088E-02 | -1.3075E-01 | 1.0136E-01 | -5.6216E-02 | 1.908E-02 | -3.5576E-03 | 3.1439E-04 |
| 12 | 9.3249 | -1.2501E-02 | -9.1449E-03 | -1.1839E-03 | 1.8308E-03 | -7.3127E-04 | 1.6666E-04 | -2.0712E-05 |
| 13 | -0.586 | -2.4962E-01 | 9.1544E-02 | -2.0127E-02 | 3.2693E-03 | -4.2181E-04 | 4.1678E-05 | -2.8404E-06 |
| 14 | -0.7876 | -2.196E-01 | 9.9887E-02 | -3.8053E-02 | 1.0286E-02 | -1.819E-03 | 2.0324E-04 | -1.3756E-05 |
| 15 | 7.2972 | -7.1962E-03 | -2.4685E-03 | 7.5858E-04 | -8.4147E-05 | 5.0635E-06 | -1.7704E-07 | 3.5761E-09 |
| 16 | -0.4499 | -1.6259E-02 | 1.0916E-03 | -1.6595E-04 | 2.6566E-05 | -1.9403E-06 | 7.2335E-08 | -1.4586E-09 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -1.8477E-02 | 2.1123E-03 |
| 2 | 4.5604E-03 | -2.5119E-04 |
| 3 | -3.0896E-02 | 5.04E-03 |
| 4 | 3.5639E-02 | -5.3115E-03 |
| 5 | -2.7982E-01 | 4.962E-02 |
| 6 | 7.366E-01 | -1.355E-01 |
| 7 | -1.0175E-01 | 2.6464E-02 |
| 8 | -1.2544E-02 | 2.2552E-03 |
| 9 | 4.1312E-02 | -4.1508E-03 |
| 10 | 2.3269E-04 | -1.8718E-05 |
| 11 | -5.1928E-06 | -6.6048E-07 |
| 12 | 1.1709E-06 | -1.5565E-08 |
| 13 | 1.1489E-07 | -2.0438E-09 |
| 14 | 5.1356E-07 | -8.1025E-09 |
| 15 | -3.8677E-11 | 1.7338E-13 |
| 16 | 1.5224E-11 | -6.4688E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.56 | mm | 0.0182 | printed | lens table of Embodiment 8 in text.md |
| f_element3 | focal length of element 3 in air |  | -400.06 | mm | 3.2 | printed | lens table of Embodiment 8 in text.md |
| f_element4 | focal length of element 4 in air |  | 12.22 | mm | 0.0978 | printed | lens table of Embodiment 8 in text.md |
| f_element5 | focal length of element 5 in air |  | -500 | mm | 4 | printed | lens table of Embodiment 8 in text.md |
| f_element6 | focal length of element 6 in air |  | -1000.08 | mm | 8 | printed | lens table of Embodiment 8 in text.md |
| f_element7 | focal length of element 7 in air |  | -13.17 | mm | 0.105 | printed | lens table of Embodiment 8 in text.md |
| f_element1 | focal length of element 1 in air |  | 4.16 | mm | 0.0333 | printed | lens table of Embodiment 8 in text.md |
| f_element8 | focal length of element 8 in air |  | -11.93 | mm | 0.0954 | printed | lens table of Embodiment 8 in text.md |
| f_element2 | focal length of element 2 in air |  | -11.26 | mm | 0.0901 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 4.6016),
  `f_element1` (calculated 4.20394), `f_element8` (calculated -11.7854). The patent means something
  else, or the number was misread.
