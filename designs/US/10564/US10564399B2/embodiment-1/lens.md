# Miniature camera lens, 6 elements, 4.3 mm, f/2

- lens: US10564399B2/embodiment-1
- source: US10564399B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.3
- f_number: 2
- half_field_deg: 39.24
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.3 mm at f/2, with a half field of 39.24
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.235 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.007 | 0.394 | 1.663967 / 70 | element 1, asphere |
| 2 | 4.174 | 0.059 | air | asphere |
| 3 | 6.282 | 0.577 | 1.550244 / 40.48 | element 2, asphere |
| 4 | 20.493 | 0.122 | air | asphere |
| 5 | 7.989 | 0.248 | 1.730224 / 23.47 | element 3, asphere |
| 6 | 2.653 | 0.16 | air | asphere |
| 7 | 6.673 | 0.631 | 1.948098 / 55.8 | element 4, asphere |
| 8 | -268.586 | 0.5 | air | asphere |
| 9 | -3.338 | 0.337 | 1.681007 / 38.33 | element 5, asphere |
| 10 | -7.94 | 0.041 | air | asphere |
| 11 | 1.748 | 0.9 | 1.708654 / 55.7 | element 6, asphere |
| 12 | 1.844 | 0.638 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.632 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.17831 | -2.1934635E-02 | 4.219299E-03 | -1.5887837E-02 | 7.976132E-03 | -9.02109E-03 | 4.966689E-03 | 0 |
| 2 | 6.3106 | -2.5457294E-02 | -4.2088316E-02 | 3.7886796E-02 | 3.026054E-03 | -1.317537E-02 | 4.153446E-03 | 0 |
| 3 | 6.6644 | 3.0882229E-02 | -3.5647414E-02 | 1.1114565E-02 | 4.6591725E-02 | -2.5116707E-02 | -1.108178E-03 | 0 |
| 4 | 192.24 | -1.4057792E-02 | 1.1578454E-02 | -1.2915465E-01 | 7.4088661E-02 | 1.5431448E-02 | -1.4939657E-02 | 0 |
| 5 | 19.722 | -1.1496567E-01 | 1.0179103E-02 | -3.7419568E-02 | -3.6385914E-02 | 8.8211946E-02 | -3.0531183E-02 | 0 |
| 6 | -27.882 | -5.310952E-03 | 3.9270068E-02 | -1.3981764E-01 | 2.0257355E-01 | -1.2988371E-01 | 3.1894976E-02 | 0 |
| 7 | -163.62 | 5.305586E-03 | -1.9371935E-02 | 6.4438541E-02 | -5.8358156E-02 | 8.17637E-04 | 2.6732357E-02 | -1.177596E-02 |
| 8 | 36131 | -5.613936E-03 | -7.5757339E-02 | 1.2605251E-01 | -9.8747539E-02 | 4.160728E-02 | -6.900826E-03 | 0 |
| 9 | -43.92 | 1.5052473E-01 | -2.8755607E-01 | 3.9257954E-01 | -4.3952428E-01 | 3.0505825E-01 | -1.1603145E-01 | 1.7938761E-02 |
| 10 | -7.6009 | -9.4041027E-02 | 2.1197524E-01 | -2.6330437E-01 | 1.7390316E-01 | -6.5257012E-02 | 1.27E-02 | -9.74E-04 |
| 11 | -18.531 | -9.4041027E-02 | 3.0814711E-02 | -3.089248E-03 | 1.102E-04 | 5.17E-05 | 1.89E-06 | -1.89E-06 |
| 12 | -10.942 | -1.3823219E-01 | 1.5875917E-02 | -2.696107E-03 | 1.77706E-04 | 3.03E-06 | -6.24E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.094041027), so one of the two was probably copied by mistake. With the printed numbers rays
  off the axis do not meet in a sharp point. The other lenses of this applicant from the same time
  have the same fault. The number is as printed.
