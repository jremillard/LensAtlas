# Miniature camera lens, 6 elements, 3.607 mm, f/2.2

- lens: US11163138B2/embodiment-1
- source: US11163138B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.607
- f_number: 2.2
- half_field_deg: 39.46
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
comprising six lenses of −+++−+ refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.607 mm at f/2.2, with a half field of 39.46 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.12 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.837 | 0.215 | 1.6713 / 19.24 | element 1, asphere |
| 2 | 1.266 | 0.039 | air | asphere |
| 3 | 1.391 | 0.558 | 1.5445 / 55.99 | element 2, asphere |
| 4 | 7.4 | 0.134 | air | asphere |
| 5 | 1.966 | 0.23 | 1.618 / 63.33 | element 3, asphere |
| 6 | 2.509 | 0.399 | air | asphere |
| 7 | -4.131 | 0.34 | 1.702 / 40.1 | element 4, asphere |
| 8 | -2.34 | 0.443 | air | asphere |
| 9 | -0.773 | 0.23 | 1.6713 / 19.24 | element 5, asphere |
| 10 | -1.053 | 0.035 | air | asphere |
| 11 | 1.673 | 0.963 | 1.5352 / 56.09 | element 6, asphere |
| 12 | 1.407 | 0.803 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0172E-00 | -1.1610E-01 | 6.1953E-02 | -5.9419E-02 | -1.0451E-02 | 1.1228E-02 | 7.6916E-02 | -6.1399E-02 |
| 2 | -2.9793E-00 | -1.3770E-01 | 2.0627E-01 | -1.1117E-01 | -3.4104E-01 | 2.2231E-01 | 6.4937E-01 | -5.7370E-01 |
| 3 | 3.8781E-01 | -2.4183E-01 | 2.1099E-01 | -2.4394E-01 | -1.3966E-01 | 1.5473E-01 | 1.8010E-01 | -2.0454E-01 |
| 4 | -3.5000E-02 | -1.2486E-01 | 1.8057E-03 | 3.6603E-02 | 4.7431E-03 | -8.3026E-02 | -8.1279E-02 | 1.5730E-01 |
| 5 | -3.7654E-00 | -1.8772E-01 | 2.0436E-02 | -5.2064E-02 | 6.3074E-02 | 4.1150E-02 | -1.0773E-01 | 9.9649E-02 |
| 6 | -1.7793E-01 | -3.9430E-02 | -1.0635E-01 | 3.6830E-02 | 1.0002E-01 | -4.7337E-02 | -1.2302E-01 | 1.0129E-01 |
| 7 | 0.0000E-00 | -1.4283E-01 | 2.2720E-02 | -2.7759E-02 | -1.2495E-02 | 4.4146E-02 | 5.5227E-02 | -6.9140E-02 |
| 8 | 2.3969E-00 | -1.0410E-01 | 3.4238E-02 | 2.2670E-02 | 7.9013E-03 | 1.6614E-02 | 8.3736E-03 | 5.6824E-04 |
| 9 | -4.2242E-00 | -6.4302E-02 | -1.1553E-02 | -1.2181E-02 | 7.6438E-03 | 1.9104E-03 | -3.1099E-03 | -8.8985E-04 |
| 10 | -4.3095E-00 | 6.2402E-03 | -2.5700E-02 | 1.3060E-03 | 2.0496E-03 | 7.2333E-04 | 3.9067E-04 | -2.1430E-04 |
| 11 | -1.3702E-01 | -1.0639E-01 | 1.7746E-02 | 3.6117E-04 | -5.5240E-05 | -7.4549E-06 | -9.8526E-06 | 1.2944E-06 |
| 12 | -6.2383E-00 | -4.5076E-02 | 9.1297E-03 | -1.4997E-03 | 9.1627E-05 | -7.3201E-07 | -1.5255E-07 | -7.1336E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.607 | mm | 0.0144 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Some aspheric terms were missing or misread in the file. All are now those of the patent.
- **Doubtful: the aspheric terms.** With the printed numbers rays do not meet in a sharp point at
  the printed F-number. One of the terms is probably misprinted, but no single change was proven.
  The numbers are as printed.
