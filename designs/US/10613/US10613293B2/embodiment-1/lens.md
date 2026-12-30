# Miniature camera lens, 6 elements, 4.042 mm, f/2.2

- lens: US10613293B2/embodiment-1
- source: US10613293B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.042
- f_number: 2.2
- half_field_deg: 44.245
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.042 mm at f/2.2, with a half field of
44.245 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.16 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.245 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.998 | 0.423 | 1.5449 / 55.93 | element 1, asphere |
| 2 | 6.572 | 0.038 | air | asphere |
| 3 | 3.145 | 0.22 | 1.6397 / 23.53 | element 2, asphere |
| 4 | 2.841 | 0.321 | air | asphere |
| 5 | -4.331 | 0.21 | 1.9229 / 18.9 | element 3, asphere |
| 6 | -13.223 | 0.099 | air | asphere |
| 7 | 4.995 | 0.494 | 1.5352 / 56.09 | element 4, asphere |
| 8 | -17.238 | 0.74 | air | asphere |
| 9 | 10.23 | 0.752 | 1.5352 / 56.09 | element 5, asphere |
| 10 | -1.664 | 0.668 | air | asphere |
| 11 | -1.924 | 0.321 | 1.7292 / 54.68 | element 6, asphere |
| 12 | 4.762 | 0.192 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.7062E-01 | 3.7723E-03 | 7.5808E-03 | -1.6652E-02 | 1.5758E-02 | 6.4716E-04 | -9.1148E-03 | 9.1702E-03 |
| 2 | -1.4000E+02 | -1.8567E-02 | 6.5283E-03 | 1.9131E-02 | 1.0169E-02 | -9.9431E-04 | -8.1469E-03 | 9.3784E-03 |
| 3 | -1.9222E+01 | -3.8105E-02 | -8.9198E-03 | 2.2719E-02 | 2.1750E-02 | 1.6145E-03 | -8.9791E-03 | -2.8964E-03 |
| 4 | -6.9016E-01 | -5.3107E-02 | -3.5921E-02 | -1.1986E-03 | 1.1125E-02 | -7.0571E-03 | -5.5521E-03 | 9.9175E-03 |
| 5 | 1.3812E+01 | 4.2291E-03 | -3.7477E-03 | -6.1809E-03 | -1.1298E-03 | -5.8939E-03 | 3.6285E-03 | 1.6346E-02 |
| 6 | 1.1131E+02 | -4.5291E-02 | 5.3247E-02 | 1.2871E-02 | -1.6622E-02 | 6.1890E-03 | -3.3320E-03 | 2.8133E-03 |
| 7 | -4.6339E+01 | -1.0856E-01 | 4.6033E-02 | 2.8021E-03 | -1.1802E-03 | -3.3309E-04 | -5.5773E-04 | -2.1592E-04 |
| 8 | 1.0757E+02 | -7.2429E-02 | 1.0693E-03 | -5.2525E-03 | 4.7161E-03 | 3.5295E-05 | -1.6649E-04 | 2.0649E-04 |
| 9 | -1.0746E+02 | -3.8507E-02 | 1.2350E-02 | -3.1991E-03 | -5.9279E-05 | 4.8764E-05 | 2.6196E-05 | -4.1017E-06 |
| 10 | -6.3568E-01 | 2.9756E-02 | 5.7298E-03 | -6.0164E-04 | 2.4199E-04 | -3.5921E-05 | -6.2482E-06 | 1.1037E-06 |
| 11 | -3.6431E+00 | -2.4970E-02 | 5.5014E-03 | 1.6430E-04 | -6.3030E-05 | -6.1439E-06 | 1.5318E-06 | -7.4867E-08 |
| 12 | 8.7981E-01 | -3.8367E-02 | 4.1231E-03 | -2.7175E-04 | 2.0036E-05 | -6.3590E-06 | 8.1364E-07 | -3.3139E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.042 | mm | 0.0162 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Some aspheric terms were missing or misread in the file. All are now those of the patent.
