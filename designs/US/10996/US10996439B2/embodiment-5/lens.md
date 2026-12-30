# Wide-angle lens, 5 elements, f/1.6

- lens: US10996439B2/embodiment-5
- source: US10996439B2
- example: Embodiment 5, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.12
- f_number: 1.6
- half_field_deg: 53.47
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly". It has
5 elements and 10 aspheric surfaces. The patent prints no focal length; the table gives 2.096 mm,
with a half field of 53.47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.8224 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 53.47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.3704 | 1.1541 | 1.53 / 55.8 | element 1, asphere |
| 2 | -2.0899 | 0.03 | air | asphere |
| 3 | 3.2468 | 0.7376 | 1.62 / 23.5 | element 2, asphere |
| 4 | 1.3327 | 1.081 | air | asphere |
| 5 | 7.6889 | 1.1034 | 1.53 / 55.8 | element 3, asphere |
| 6 | -5.3517 | 0.3021 | air | asphere |
| 7 | 2.5357 | 1.027 | 1.53 / 55.8 | element 4, asphere |
| 8 | -15.4365 | 0.6247 | air | asphere |
| 9 | 1.6267 | 1.0031 | 1.53 / 55.8 | element 5, asphere |
| 10 | 1.6939 | 0.8181 | air | asphere |
| 11 | infinity | 0.21 | 1.51 / 64.2 |  |
| 12 | infinity | 0.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -8.4479 | 1.2707E-02 | -1.9511E-03 | 2.2354E-04 | -1.6499E-05 | 7.5069E-07 | -1.9038E-08 | 2.0878E-10 |
| 2 | -13.947 | 1.5174E-02 | -3.1832E-03 | 5.3507E-04 | -5.9884E-05 | 4.1174E-06 | -1.5277E-07 | 2.3078E-09 |
| 3 | 1.2088 | 1.269E-02 | -3.296E-02 | 2.5731E-02 | -1.1304E-02 | 2.7434E-03 | -3.5229E-04 | 1.7918E-05 |
| 4 | 0.2149 | -1.697E-01 | 3.3129E-01 | -5.9784E-01 | 8.0103E-01 | -6.695E-01 | 2.9886E-01 | -5.3808E-02 |
| 5 | 8.9909 | -1.0676E-02 | 7.667E-03 | -1.6177E-02 | 1.6991E-02 | -8.5129E-03 | 2.0034E-03 | -1.7996E-04 |
| 6 | 5.1776 | -8.8309E-02 | 3.7772E-02 | -1.624E-02 | -3.3808E-04 | 2.95E-03 | -8.8405E-04 | 7.9929E-05 |
| 7 | -7.2595 | -2.435E-02 | 2.1144E-02 | -1.2339E-02 | 4.0102E-03 | -7.2379E-04 | 6.7526E-05 | -2.5316E-06 |
| 8 | 9.0595 | -7.7622E-02 | 5.1981E-02 | -2.2034E-02 | 6.3112E-03 | -1.0535E-03 | 9.1247E-05 | -3.1842E-06 |
| 9 | -0.8742 | -1.1137E-01 | 1.714E-02 | -1.0223E-02 | 6.4028E-03 | -1.7771E-03 | 2.3058E-04 | -1.1685E-05 |
| 10 | -2.3662 | 3.1667E-03 | -4.1313E-02 | 2.193E-02 | -6.4894E-03 | 1.1313E-03 | -1.0496E-04 | 3.9159E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.05 | mm | 0.042 | printed | last thickness of the lens table in text.md |
| f | focal length |  | 2.12 | mm | 0.0299 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.1 %
  short (2.096 instead of 2.12 mm).
- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 2.096 mm follows from the table.
