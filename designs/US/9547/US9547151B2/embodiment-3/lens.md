# Miniature camera lens, 6 elements, f/2

- lens: US9547151B2/embodiment-3
- source: US9547151B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: 2
- half_field_deg: 33.67
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Imaging lens system and
electronic apparatus employing the same". It has 6 elements and 12 aspheric surfaces. The patent prints no focal length; the table gives 6.83 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.67 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.982 | 1.3 | 1.605 / 57.44 | element 1, asphere |
| 2 | 62.275 | 0.175 | air | stop, asphere |
| 3 | 8.833 | 0.5 | 1.643 / 22.4 | element 2, asphere |
| 4 | 3.427 | 0.823 | air | asphere |
| 5 | -496.112 | 0.8 | 1.544 / 56.09 | element 3, asphere |
| 6 | -4.826 | 0.05 | air | asphere |
| 7 | -3.105 | 0.6 | 1.636 / 23.9 | element 4, asphere |
| 8 | -3.538 | 0.05 | air | asphere |
| 9 | -3.648 | 0.9 | 1.544 / 56.09 | element 5, asphere |
| 10 | -4.25 | 0.353 | air | asphere |
| 11 | 5.005 | 1.654 | 1.544 / 56.09 | element 6, asphere |
| 12 | 2.699 | 0.537 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 0.77 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.02841 | 6.0343E-04 | -3.437E-04 | 2.3442E-04 | -4.9105E-05 | 0 | 0 |
| 2 | -99 | -5.4121E-03 | 5.2825E-03 | -1.9155E-03 | 2.8056E-04 | -1.9261E-05 | 0 |
| 3 | 5.3254 | -1.9756E-02 | 1.3463E-02 | -4.9561E-03 | 1.0525E-03 | -1.1575E-04 | 0 |
| 4 | 0 | -1.3771E-02 | 1.0445E-02 | -2.5179E-03 | 4.3655E-04 | 0 | 0 |
| 5 | 99 | -2.9215E-02 | -2.1788E-04 | -7.6378E-04 | -1.9526E-04 | 0 | 0 |
| 6 | 4.4803 | -3.1784E-02 | 4.4117E-03 | -8.5439E-04 | 2.7208E-05 | 0 | 0 |
| 7 | -0.29803 | 1.5279E-03 | 1.1307E-04 | 7.7762E-05 | 1.7347E-05 | 4.4815E-08 | 0 |
| 8 | 0 | 1.2468E-03 | 4.8264E-04 | 1.7443E-05 | 6.363E-06 | -1.7403E-08 | 0 |
| 9 | 0 | 4.1248E-03 | 1.3983E-04 | 6.6016E-05 | 3.2594E-06 | -8.8485E-07 | 0 |
| 10 | -6.0651 | -5.4178E-03 | 2.8885E-03 | -6.7704E-04 | 7.8788E-05 | -3.4434E-06 | 0 |
| 11 | -12.84 | -1.8999E-02 | 1.3665E-03 | 2.7447E-05 | -3.8745E-06 | -3.0647E-08 | 5.2018E-09 |
| 12 | -2.9249 | -1.7323E-02 | 2.0563E-03 | -1.7497E-04 | 8.1473E-06 | -1.7565E-07 | 1.3955E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.77 | mm | 0.14 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 6.83 mm follows from the table. The entrance pupil is this divided by the printed
  F-number, 1.899.
- F-number and half field are from Table 12 of the patent, which lists all five embodiments.
