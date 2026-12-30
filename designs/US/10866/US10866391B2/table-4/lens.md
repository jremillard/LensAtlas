# Wide-angle lens, 4 elements, 2.12 mm, f/1.18

- lens: US10866391B2/table-4
- source: US10866391B2
- example: Table 4, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.12
- f_number: 1.18
- half_field_deg: 54.94
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Imaging lens assembly". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.12 mm at f/1.18, with a half field of
54.94 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.94 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.6351 | 0.8404 | 1.53 / 55.8 | element 1, asphere |
| 2 | 25.0907 | 0.05 | air | asphere |
| 3 | 1.2925 | 0.7981 | 1.62 / 23.5 | element 2, asphere |
| 4 | 1.8989 | 0.5363 | air | asphere |
| 5 | infinity | 0.5908 | air | stop in the patent, stop |
| 6 | 6.2775 | 2.0076 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | -1.781 | 0.0769 | air | 6 in the patent, asphere |
| 8 | 2.3082 | 0.7619 | 1.53 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | 2.9396 | 1.5171 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.3284 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -9.9638 | 3.8449E-02 | -9.9796E-03 | 1.8777E-03 | -2.2314E-04 | 1.6022E-05 | -6.1816E-07 | 9.7029E-09 |
| 2 | -4.2257 | 8.2259E-02 | -3.5945E-02 | 9.3429E-03 | -1.262E-03 | 3.5224E-05 | 8.7741E-06 | -6.5058E-07 |
| 3 | -1.5677 | -6.7926E-02 | 8.602E-02 | -8.3997E-02 | 4.3788E-02 | -1.3274E-02 | 2.2629E-03 | -1.6846E-04 |
| 4 | -3.0417 | 5.4191E-02 | -9.6357E-02 | 3.9374E-01 | -7.5058E-01 | 7.5523E-01 | -3.8767E-01 | 8.2335E-02 |
| 6 | -11.8823 | -3.5039E-03 | -1.1097E-04 | -1.9807E-03 | 1.8783E-03 | -8.8957E-04 | 2.2841E-04 | -2.226E-05 |
| 7 | -0.5463 | -7.4744E-03 | -9.3078E-03 | 2.239E-02 | -1.6684E-02 | 6.1923E-03 | -1.1695E-03 | 8.981E-05 |
| 8 | -5.8041 | 2.3178E-02 | -1.6282E-02 | 1.0797E-02 | -4.0245E-03 | 7.5234E-04 | -7.1217E-05 | 2.7274E-06 |
| 9 | -9.3152 | 3.2462E-02 | -3.5755E-02 | 2.3421E-02 | -8.312E-03 | 1.5393E-03 | -1.4423E-04 | 5.4115E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.12 | mm | 0.00848 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 2.13351). The
  patent means something else, or the number was misread.
