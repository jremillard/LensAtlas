# Miniature camera lens, 6 elements, 3.367 mm, f/1.8

- lens: US11422342B2/table-13
- source: US11422342B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.367
- f_number: 1.8
- half_field_deg: 42.48
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including six lenses of +-+-+—refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.367 mm at f/1.8, with a half field of 42.48 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.485 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.295 | air | stop in the patent, stop |
| 2 | 1.554 | 0.532 | 1.5463 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 3.696 | 0.078 | air | 2 in the patent, asphere |
| 4 | 2.868 | 0.222 | 1.6672 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 2.165 | 0.191 | air | 4 in the patent, asphere |
| 6 | 6.785 | 0.289 | 1.5463 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | 19.37 | 0.149 | air | 6 in the patent, asphere |
| 8 | 3.163 | 0.282 | 1.6403 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | 2.518 | 0.178 | air | 8 in the patent, asphere |
| 10 | -6.903 | 0.774 | 1.5463 / 55.99 | 9 in the patent, element 5, asphere |
| 11 | -0.901 | 0.179 | air | 10 in the patent, asphere |
| 12 | -194.995 | 0.446 | 1.537 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 0.983 | 0.555 | air | 12 in the patent, asphere |
| 14 | infinity | 0.2 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.356 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.45008 | -2.6237E-02 | 7.7937E-02 | -3.8024E-01 | 1.0433E+00 | -1.6374E+00 | 1.3501E+00 | -4.6053E-01 |
| 3 | -32.327 | -1.1442E-01 | 6.3855E-02 | 7.4038E-01 | -2.6222E+00 | 4.0873E+00 | -3.1151E+00 | 8.4518E-01 |
| 4 | 0.76083 | -3.1053E-01 | 1.432E-01 | 1.3276E+00 | -4.5258E+00 | 6.7871E+00 | -4.9792E+00 | 1.295E+00 |
| 5 | -2.2386 | -1.5046E-01 | 1.2266E-01 | 6.2022E-01 | -2.1515E+00 | 2.915E+00 | -1.853E+00 | 3.5144E-01 |
| 6 | 2.5171 | -1.5785E-02 | -2.4958E-01 | 6.5173E-01 | -1.3726E+00 | 1.6063E+00 | -1.4113E+00 | 7.3272E-01 |
| 7 | -35.631 | -7.4286E-02 | -7.204E-01 | 3.1482E+00 | -7.5759E+00 | 1.0131E+01 | -7.3628E+00 | 2.3648E+00 |
| 8 | -0.9642 | -3.7624E-01 | -7.9246E-02 | 5.8783E-01 | -8.3902E-01 | 4.4469E-01 | 1.4002E-01 | -1.5163E-01 |
| 9 | -44.235 | 2.4159E-02 | -5.827E-01 | 1.0797E+00 | -1.228E+00 | 8.9057E-01 | -3.4685E-01 | 5.3727E-02 |
| 10 | 20.16 | 4.3373E-02 | -3.8327E-02 | -1.6874E-01 | 2.636E-01 | -1.3827E-01 | 3.1261E-02 | -2.6136E-03 |
| 11 | -4.6826 | -2.4553E-01 | 4.0838E-01 | -5.2615E-01 | 4.1633E-01 | -1.7335E-01 | 3.5766E-02 | -2.9252E-03 |
| 12 | 6967.7 | -1.6965E-01 | 7.6666E-02 | -5.9129E-02 | 3.9172E-02 | -1.2605E-02 | 1.9037E-03 | -1.1028E-04 |
| 13 | -6.46 | -1.0675E-01 | 5.3945E-02 | -2.2505E-02 | 5.9066E-03 | -9.0497E-04 | 7.2128E-05 | -2.1873E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.367 | mm | 0.0135 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.485 deg | 3.147 | mm | 0.0629 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- Index: the patent says that the index is at the d line, but 4 of the 5 materials are known glasses
  or plastics that have this index at 555 nm, and 1 fits the d line. So the line named in the patent
  is probably wrong. It is kept here as printed.
