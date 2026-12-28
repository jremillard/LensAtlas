# Camera lens, 4 elements, 10.35 mm, f/2.8

- lens: US11262530B2/example-1
- source: US11262530B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.35
- f_number: 2.8
- half_field_deg: 14.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens composed of five
optical elements". It has 4 elements and 10 aspheric surfaces. The focal length is 10.35 mm at
f/2.8, with a half field of 14.2 degrees.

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
- Half field: 14.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5173 | air | stop |
| 2 | 2.803 | 0.8669 | 1.544 / 55.86 | element 1, asphere |
| 3 | 6.7578 | 0.1046 | air | asphere |
| 4 | 11.7546 | 0.3514 | 1.65 / 21.54 | element 2, asphere |
| 5 | 4.5076 | 0.8248 | air | asphere |
| 6 | 2.8696 | 0.9271 | 1.535 / 55.66 | element 3, asphere |
| 7 | 4.3031 | 0.8436 | air | asphere |
| 8 | infinity | 0.4974 | 1.65 / 21.54 | asphere |
| 9 | infinity | 0.6292 | air | asphere |
| 10 | 3.9553 | 0.5342 | 1.535 / 55.66 | element 4, asphere |
| 11 | 2.7041 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 3.6643 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -5.273323E-03 | -1.072083E-03 | -3.064622E-04 | 0 | 0 | 0 | 0 |
| 3 | 0 | -1.563722E-02 | 1.214402E-03 | -2.630533E-04 | -3.156556E-05 | 7.253542E-06 | 0 | 0 |
| 4 | 0 | -8.122403E-03 | 5.626665E-03 | -9.033017E-04 | 0 | 0 | 0 | 0 |
| 5 | -6.07 | 1.085686E-03 | 2.850243E-03 | 1.735028E-04 | -1.075789E-04 | -1.87158E-05 | 0 | 0 |
| 6 | 0 | -1.75894E-02 | -3.594036E-03 | 2.227164E-03 | -2.815564E-04 | 3.279344E-04 | -1.226767E-04 | 1.437481E-05 |
| 7 | 0 | -1.287138E-02 | -2.579278E-03 | -1.825874E-03 | 2.963604E-03 | -9.58611E-04 | 1.262241E-04 | 0 |
| 8 | 0 | -2.753038E-02 | 3.01612E-02 | -1.140848E-02 | -5.161968E-03 | 5.528321E-03 | -1.997011E-03 | 2.599796E-04 |
| 9 | 0 | -7.559557E-02 | 7.741048E-02 | -4.195589E-02 | 1.227744E-02 | -2.369911E-03 | 1.970815E-04 | 1.585783E-05 |
| 10 | 0 | -2.161895E-01 | 7.808294E-02 | -1.97108E-03 | -2.010638E-02 | 1.084291E-02 | -2.442818E-03 | 2.209336E-04 |
| 11 | -9 | -1.261448E-01 | 6.438565E-02 | -2.411793E-02 | 4.702607E-03 | -4.370171E-05 | -1.359987E-04 | 1.594514E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.35 | mm | 0.0414 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
