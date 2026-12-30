# Miniature camera lens, 5 elements, 3.392 mm, f/2.45

- lens: US9465193B2/embodiment-1
- source: US9465193B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.392
- f_number: 2.45
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Imaging lens system". It
has 5 elements and 9 aspheric surfaces. The focal length is 3.392 mm at f/2.45, with a half field of
33.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2808 | 0.6395 | 1.53556 | element 1, asphere |
| 2 | -4.8972 | 0 | air | asphere |
| 3 | infinity | 0.04 | air | stop |
| 4 | 15.6941 | 0.3 | 1.64 / 23 | element 2, asphere |
| 5 | 1.7578 | 0.2366 | air | asphere |
| 6 | 14.5247 | 0.355 | 1.53556 | element 3, asphere |
| 7 | infinity | 0.3158 | air |  |
| 8 | -3.3848 | 0.4651 | 1.64 / 23 | element 4, asphere |
| 9 | -6.0164 | 0.055 | air | asphere |
| 10 | 1.4852 | 0.5598 | 1.53556 | element 5, asphere |
| 11 | 1.2161 | 0.1592 | air | asphere |
| 12 | infinity | 0.3 | 1.62 / 64 |  |
| 13 | infinity | 0.484 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.12228 | -2.0268E-02 | -3.2093E-03 | -6.2545E-02 | 1.4958E-02 | -7.7274E-02 | 0 |
| 2 | -84.005 | 1.0595E-02 | -2.4612E-02 | -4.8359E-02 | -3.2281E-01 | 4.4865E-01 | 0 |
| 4 | 226.65 | 3.8853E-02 | 1.6968E-01 | -5.0896E-01 | 6.4475E-01 | -1.8144E-01 | 0 |
| 5 | -7.1177 | 1.1323E-01 | 2.7285E-01 | -5.3768E-01 | 7.1675E-01 | 1.3115E-02 | 0 |
| 6 | -2860.1 | -1.5415E-02 | -9.8918E-02 | 2.1313E-01 | -2.1624E-01 | -1.5116E-01 | 0 |
| 8 | -165.2 | -5.3759E-02 | 2.8354E-02 | -2.3139E-01 | 7.561E-02 | 1.7044E-01 | -2.0452E-01 |
| 9 | 17.746 | -1.602E-02 | -3.3696E-03 | -3.1589E-02 | 3.2587E-02 | -1.9109E-02 | 4.4184E-03 |
| 10 | -15.904 | -2.4114E-01 | 7.061E-02 | 1.4387E-02 | -7.8137E-03 | 3.2546E-04 | 1.2257E-04 |
| 11 | -7.1275 | -1.4281E-01 | 5.7939E-02 | -2.1812E-02 | 4.0942E-03 | -2.7102E-04 | 5.7266E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.392 | mm | 0.0136 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
