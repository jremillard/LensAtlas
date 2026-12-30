# Camera lens, 6 elements, 11.6 mm, f/2.23

- lens: US11892605B2/table-9
- source: US11892605B2
- example: Table 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.6
- f_number: 2.23
- half_field_deg: 32.66
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 11.6 mm at f/2.23, with a half field of 32.66
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.364 behind surface 9, as printed in the patent. The patent counts it from the front of the
  first lens: 2.882 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.66 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -2.882 | air | printed place of the stop |
| 2 | 8.706 | 0.888 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -6.089 | 0.03 | air | 2 in the patent, asphere |
| 4 | 10.203 | 0.355 | 1.64 / 23.54 | 3 in the patent, element 2, asphere |
| 5 | 6.003 | 0.191 | air | 4 in the patent, asphere |
| 6 | -6.317 | 0.453 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 170.295 | 0.281 | air | 6 in the patent, asphere |
| 8 | 156.183 | 0.32 | 1.64 / 23.54 | 7 in the patent, element 4, asphere |
| 9 | 18.706 | 0.556 | air | 8 in the patent, asphere |
| 10 | 6.605 | 0.95 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -19.303 | 5.778 | air | 10 in the patent, asphere |
| 12 | -17.372 | 2.304 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | 9.034 | 1.193 | air | 12 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.9344 | -3.1352E-03 | -4.5357E-04 | -8.4971E-05 | 2.9214E-05 | -1.6505E-06 | -1.28E-06 | 3.3265E-07 |
| 3 | -1.9403 | 4.2687E-03 | 3.5287E-04 | -5.9908E-04 | 1.9188E-04 | -4.0253E-05 | 5.6241E-06 | -4.9339E-07 |
| 4 | -99 | -7.2129E-03 | -3.5201E-03 | 2.8003E-03 | -1.1862E-03 | 2.9998E-04 | -4.4813E-05 | 3.8424E-06 |
| 5 | -19.725 | -7.5772E-03 | -1.9624E-03 | 1.2612E-03 | -4.0339E-04 | 9.1719E-05 | -1.3515E-05 | 1.1821E-06 |
| 6 | -1.3091 | 3.6851E-02 | -9.2486E-03 | 2.1527E-03 | -2.6708E-04 | 1.855E-05 | -4.3274E-06 | 1.1868E-06 |
| 7 | 99 | 1.6275E-02 | -5.3941E-03 | 1.7004E-03 | -4.2331E-04 | 7.7239E-05 | -8.6607E-06 | 4.0763E-07 |
| 8 | 99 | -1.767E-02 | 1.1451E-02 | -3.3323E-03 | 6.1135E-04 | -6.4473E-05 | 3.0928E-06 | -2.4798E-08 |
| 9 | -15.287 | -2.0348E-02 | 1.2031E-02 | -3.4794E-03 | 6.9581E-04 | -9.3342E-05 | 7.4144E-06 | -2.5192E-07 |
| 10 | 3.6999 | -9.8456E-03 | 2.4054E-03 | -4.6384E-04 | 7.6136E-05 | -9.2375E-06 | 7.2515E-07 | -3.2363E-08 |
| 11 | 9.1187 | 1.8761E-03 | 5.3112E-06 | 1.9787E-04 | -4.9621E-05 | 8.8157E-06 | -7.99E-07 | 2.6721E-08 |
| 12 | 5.5064 | -4.404E-03 | 1.8296E-04 | -1.2216E-05 | 9.0748E-07 | -4.1157E-08 | 1.193E-09 | -1.5905E-11 |
| 13 | -8.8 | -2.4424E-03 | 1.61E-04 | -1.0754E-05 | 5.6414E-07 | -2.1487E-08 | 5.5715E-10 | -9.2535E-12 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -3.2807E-08 | 1.201E-09 |
| 3 | 2.4078E-08 | -4.8773E-10 |
| 4 | -1.705E-07 | 2.8497E-09 |
| 5 | -5.5099E-08 | 1.0818E-09 |
| 6 | -1.4133E-07 | 6.1522E-09 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 2.5296E-10 | -2.8164E-21 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |
| 13 | 8.8975E-14 | -3.7642E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.6 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.66 deg | 7.5 | mm | 0.15 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- Corrected on 2026-12-30: the stop is 0.364 behind surface 9; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the fourth and the
  fifth lens, and the printed distance of 2.882 leads there. At half to two thirds of the field the
  light spot is now 30 micrometers (rms radius); before, it was 523.
