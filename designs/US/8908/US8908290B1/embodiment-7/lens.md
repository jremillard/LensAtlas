# Wide-angle lens, 6 elements, 2.6 mm, f/2.19

- lens: US8908290B1/embodiment-7
- source: US8908290B1
- example: Embodiment 7, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.6
- f_number: 2.19
- half_field_deg: 47.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal length
is 2.6 mm at f/2.19, with a half field of 47.1 degrees.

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
- Half field: 47.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.058 | air | stop |
| 2 | 2.421 | 0.252 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.254 | 0.1 | air | asphere |
| 4 | 1.413 | 0.269 | 1.544 / 55.9 | element 2, asphere |
| 5 | 1.673 | 0.127 | air | asphere |
| 6 | 2.969 | 0.65 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.15 | 0.328 | air | asphere |
| 8 | -0.461 | 0.26 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.082 | 0.05 | air | asphere |
| 10 | 1.34 | 0.599 | 1.544 / 55.9 | element 5, asphere |
| 11 | -9.725 | 0.05 | air | asphere |
| 12 | 0.872 | 0.35 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.865 | 0.6 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 0.454 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.6271 | -9.2343E-02 | 1.36E-01 | 1.963E-01 | -4.9418E+00 | 1.3682E+01 | -1.2942E+01 |
| 3 | -4.447 | -3.3021E-01 | 4.1974E-01 | -1.1705E+00 | 1.6733E-01 | 6.6949E-01 | -3.4243E-01 |
| 4 | -4.1491 | -2.339E-01 | 7.147E-01 | -2.044E+00 | 1.7301E+00 | -2.8978E-01 | -1.282E+00 |
| 5 | -4.6094 | -1.0419E-01 | -1.4577E-02 | 8.5196E-01 | -3.091E+00 | 3.7382E+00 | -1.7168E+00 |
| 6 | -2.1551 | -1.4213E-01 | 1.3414E-01 | -6.8302E-01 | 9.6984E-01 | -7.336E-01 | 2.6776E-01 |
| 7 | 2.8856 | -2.5864E-02 | 3.2334E-02 | -7.9934E-01 | 2.1894E+00 | -2.4146E+00 | 9.7022E-01 |
| 8 | -1.3915 | 7.9415E-01 | -3.5253E+00 | 8.6596E+00 | -1.039E+01 | 6.0711E+00 | -1.3996E+00 |
| 9 | -1.5771 | 1.872E-01 | -1.099E+00 | 2.32E+00 | -2.0549E+00 | 8.4844E-01 | -1.3526E-01 |
| 10 | -3.9883 | -7.3274E-02 | 6.9754E-02 | -6.0081E-02 | 2.9577E-02 | -8.2079E-03 | 8.8609E-04 |
| 11 | -5.738 | 1.9211E-01 | -2.1644E-01 | 1.1728E-01 | -3.3057E-02 | 4.4423E-03 | -2.1974E-04 |
| 12 | -2.6746 | -2.1681E-01 | -2.7649E-03 | 5.1477E-02 | -1.901E-02 | 2.7665E-03 | -1.4641E-04 |
| 13 | -1.0665 | -4.106E-01 | 1.8692E-01 | -5.3792E-02 | 9.6061E-03 | -9.7356E-04 | 4.2255E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.6 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
