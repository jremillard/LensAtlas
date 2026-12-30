# Miniature camera lens, 6 elements, 4.055 mm, f/2

- lens: US10209492B1/embodiment-2
- source: US10209492B1
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.055
- f_number: 2
- half_field_deg: 40.895
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.055 mm at f/2, with a half field of
40.895 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.269 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.895 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.848 | 0.389 | 1.535 / 56.3 | element 1, asphere |
| 2 | 2.329 | 0.086 | air | asphere |
| 3 | 2.252 | 0.449 | 1.514 / 56.8 | element 2, asphere |
| 4 | 4.94 | 0.278 | air | asphere |
| 5 | -113.728 | 0.187 | 2.085837 / 20 | element 3, asphere |
| 6 | -90.25 | 0.34 | air | asphere |
| 7 | -2.764 | 0.522 | 1.53 / 68.82 | element 4, asphere |
| 8 | -1.463 | 0.05 | air | asphere |
| 9 | -2.465 | 0.249 | 1.614 / 25.6 | element 5, asphere |
| 10 | -8.986 | 0.268 | air | asphere |
| 11 | 2.408 | 0.956 | 2.080749 / 43.75 | element 6, asphere |
| 12 | 1.962374 | 0.699 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.675 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.45963 | -1.6074927E-02 | 4.945549E-03 | -1.0875544E-02 | 1.3310939E-02 | -1.0466726E-02 | 2.451649E-03 | -6.62E-04 |
| 2 | -0.37983 | -4.9577103E-02 | 5.774298E-03 | 7.486289E-03 | -6.305638E-03 | -1.6972257E-02 | 6.959908E-03 | -1.460599E-03 |
| 3 | -4.9505 | 2.323515E-03 | -3.5958521E-02 | 7.855192E-03 | 3.518964E-02 | -7.5518138E-02 | 3.0605888E-02 | -4.623072E-03 |
| 4 | 11.065 | -3.8526542E-02 | -3.7970721E-02 | -4.38481E-02 | 5.5787071E-02 | -6.9231215E-02 | 2.7972544E-02 | -5.63E-04 |
| 5 | -14189000 | -7.2109362E-02 | -2.5750928E-02 | -6.4257784E-02 | -9.609297E-03 | 2.779729E-02 | 4.079943E-03 | -1.739984E-03 |
| 6 | -4551400 | -4.8533915E-02 | 2.7809225E-02 | -1.3968715E-01 | 1.5418043E-01 | -8.6534123E-02 | 2.0893147E-02 | -1.10826E-04 |
| 7 | 2.867 | -4.0961239E-02 | 6.0917299E-02 | 7.9219557E-02 | -5.5872389E-02 | -1.2165396E-02 | 2.0295695E-02 | -4.83E-03 |
| 8 | -0.34626 | -1.293472E-03 | -2.7208798E-02 | 6.5295076E-02 | -3.5991333E-02 | 1.8417469E-02 | -2.844988E-03 | -4.93E-05 |
| 9 | -15.999 | 6.1287263E-02 | -2.1066279E-01 | 3.5941664E-01 | -4.3115533E-01 | 3.0182784E-01 | -1.12E-01 | 1.6729399E-02 |
| 10 | -14.528 | -1.4708138E-01 | 2.3147969E-01 | -2.5824423E-01 | 1.7146599E-01 | -6.3671071E-02 | 1.2373569E-02 | -9.9E-04 |
| 11 | -16.988 | -1.4708138E-01 | 3.1587749E-02 | -2.289016E-03 | -2.71302E-04 | 1.49381E-05 | 7.71611E-06 | -7.4E-07 |
| 12 | -10.643 | -1.1166705E-01 | 1.6101909E-02 | -2.977514E-03 | 3.24E-04 | -1.77E-05 | 3.63E-07 | -3.14E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.055 | mm | 0.0162 | printed | lens table of Embodiment 2 in text.md |
| ih | image height of the chief ray, magnitude | 40.895 deg | 3.512 | mm | 0.105 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
