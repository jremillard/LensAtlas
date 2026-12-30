# Miniature camera lens, 6 elements, 4.179 mm, f/2.2

- lens: US9612420B2/embodiment-3
- source: US9612420B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.179
- f_number: 2.2
- half_field_deg: 34.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.179 mm at f/2.2, with a half field of
34.55 degrees.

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
- Half field: 34.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.283 | air | stop |
| 2 | 1.692 | 0.571 | 1.532 / 56 | element 1, asphere |
| 3 | -11.08 | 0.035 | air | asphere |
| 4 | 3.396 | 0.25 | 1.64 / 23.5 | element 2, asphere |
| 5 | 1.545 | 0.345 | air | asphere |
| 6 | -12.358 | 0.38 | 1.532 / 56 | element 3, asphere |
| 7 | -2.679 | 0.135 | air | asphere |
| 8 | -3.806 | 0.275 | 1.532 / 56 | element 4, asphere |
| 9 | -4.518 | 0.233 | air | asphere |
| 10 | -0.915 | 0.384 | 1.64 / 23.5 | element 5, asphere |
| 11 | -1.216 | 0.03 | air | asphere |
| 12 | 2.236 | 1.083 | 1.532 / 56 | element 6, asphere |
| 13 | 1.89 | 0.632 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.594 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.024935 | 6.1982E-03 | 1.6672E-02 | -4.0138E-02 | -1.1146E-02 | 9.4442E-02 | -7.5334E-02 | 0 |
| 3 | 0 | -3.0405E-02 | 1.4351E-01 | -1.6538E-01 | 1.8838E-02 | 5.2331E-02 | -3.8476E-02 | 0 |
| 4 | -51.838 | -7.4446E-02 | 7.9806E-02 | 4.8021E-02 | -1.6577E-01 | 5.9351E-02 | 2.2383E-02 | 0 |
| 5 | -6.4561 | -1.9008E-02 | 1.8022E-04 | 1.6581E-01 | -2.7191E-01 | 1.669E-01 | -1.3902E-02 | 0 |
| 6 | 0 | -4.3935E-03 | -6.1166E-02 | -5.2659E-03 | 6.4856E-02 | 2.3961E-04 | -8.5278E-03 | 0 |
| 7 | -16.306 | -4.9958E-02 | -6.1745E-02 | 2.4649E-02 | -2.8158E-04 | 2.128E-02 | 6.4907E-03 | 0 |
| 8 | 0 | -1.0094E-01 | -9.5643E-02 | 5.9408E-02 | -4.9779E-02 | 3.317E-02 | 7.2937E-02 | -3.7742E-02 |
| 9 | 1.0634 | -1.0246E-01 | -2.583E-02 | 2.8091E-02 | 3.4309E-02 | -1.0113E-02 | 1.0099E-04 | 1.0632E-03 |
| 10 | -4.9267 | -4.0937E-02 | -2.8879E-03 | 1.0001E-01 | -5.1184E-02 | -1.9678E-03 | 4.9226E-03 | -1.2867E-03 |
| 11 | -0.76844 | 1.2842E-01 | -4.1892E-02 | 2.9362E-02 | 9.6077E-03 | -4.6092E-03 | -3.7492E-03 | 1.2418E-03 |
| 12 | -22.471 | -1.5481E-01 | 9.3432E-02 | -6.5842E-02 | 3.8488E-02 | -1.2234E-02 | 1.905E-03 | -1.1546E-04 |
| 13 | -9.2959 | -6.6522E-02 | 2.9355E-02 | -1.368E-02 | 4.4527E-03 | -9.0839E-04 | 1.0176E-04 | -4.7031E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.179 | mm | 0.0167 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
