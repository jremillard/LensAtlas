# Miniature camera lens, 4 elements, 2.56 mm, f/1.24

- lens: US11137571B2/embodiment-3
- source: US11137571B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.56
- f_number: 1.24
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Camera lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.56 mm at f/1.24.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.98.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5969 | 0.5336 | 1.62 / 23.5 | element 1, asphere |
| 2 | 2.3046 | 0.1621 | air | asphere |
| 3 | infinity | 0.2317 | air | stop in the patent, stop |
| 4 | 1.5219 | 0.3797 | 1.53 / 55.8 | 3 in the patent, element 2, asphere |
| 5 | 2.3004 | 0.4121 | air | 4 in the patent, asphere |
| 6 | 17.3641 | 0.4832 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | -2.3038 | 0.2762 | air | 6 in the patent, asphere |
| 8 | 1.2824 | 0.26 | 1.53 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | 0.8774 | 0.2014 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.4499 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.7354 | -2.4003E-02 | -7.5346E-03 | -6.7209E-03 | 6.0803E-03 | -2.1473E-02 | 1.2364E-02 | -1.7349E-03 |
| 2 | -6.3459 | -4.0073E-02 | -2.3053E-02 | -2.7752E-02 | 1.6195E-02 | 3.3039E-03 | -2.7646E-03 | 1.1259E-03 |
| 4 | 0.5587 | -1.1578E-01 | -5.0949E-03 | -1.9019E-01 | 1.517E-01 | -7.7018E-02 | 1.4587E-02 | 2.2859E-02 |
| 5 | 3.4656 | 1.348E-02 | -1.3969E-01 | -9.4474E-02 | 1.8379E-01 | -2.4467E-01 | 1.0573E-01 | 6.9279E-03 |
| 6 | 0 | 3.6031E-02 | -1.6504E-01 | 2.2961E-01 | -1.5991E-01 | 8.5202E-02 | -7.9465E-02 | 1.5351E-02 |
| 7 | -0.537 | -2.2493E-01 | 6.6619E-01 | -1.2917E+00 | 1.586E+00 | -1.011E+00 | 3.0611E-01 | -3.4677E-02 |
| 8 | -15.983 | -6.3749E-01 | 5.5138E-01 | -4.7617E-01 | 4.1691E-01 | -2.1333E-01 | 5.3312E-02 | -5.1217E-03 |
| 9 | -5.1778 | -3.7089E-01 | 3.4114E-01 | -2.2096E-01 | 8.8733E-02 | -1.9355E-02 | 1.5132E-03 | 5.872E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.56 | mm | 0.0102 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: the table prints 0.0000, which cannot be. The six other embodiments print 400,
  and that is used here.
