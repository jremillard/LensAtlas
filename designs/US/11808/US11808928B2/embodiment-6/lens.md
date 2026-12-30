# Zoom lens, 5 elements, 0.615 mm

- lens: US11808928B2/embodiment-6
- source: US11808928B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 5
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Combined zoom dual-camera lens
assembly". It has 5 elements and 9 aspheric surfaces. The focal length is 0.615 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05 behind surface 6, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.5161 | 0.24 | 1.55 / 56.1 | element 1, asphere |
| 2 | 1.0919 | 0.8086 | air | asphere |
| 3 | 1.648 | 0.5907 | 1.67 / 20.4 | element 2, asphere |
| 4 | 97.9056 | 0.0929 | air | asphere |
| 5 | -6.8235 | 0.7732 | 1.55 / 56.1 | element 3, conic |
| 6 | -1.5338 | 0.1143 | air | asphere |
| 7 | 2.3218 | 0.24 | 1.67 / 20.4 | element 4, asphere |
| 8 | 1.0503 | 0.0616 | air | asphere |
| 9 | 2.2001 | 0.4966 | 1.54 / 55.9 | element 5, asphere |
| 10 | -0.6938 | 0.3125 | air | asphere |
| 11 | infinity | 0.2164 | 1.52 / 64.2 |  |
| 12 | infinity | 0.6532 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.8783 | 7.1496E-01 | -7.3904E-01 | 5.4648E-01 | -2.8835E-01 | 1.0601E-01 | -2.6372E-02 | 4.2289E-03 |
| 2 | 0.0752 | 4.3695E-01 | -2.4807E-01 | 6.0866E+00 | -1.0806E+01 | -2.5738E+01 | 1.2662E+02 | -1.9521E+02 |
| 3 | 0.608 | -3.5564E-01 | 1.5736E+00 | -2.4402E+00 | -6.3089E+00 | 4.0733E+01 | -9.5195E+01 | 1.1347E+02 |
| 4 | -98.9919 | -4.7575E-01 | 5.5834E+00 | -3.2705E+01 | 1.0684E+02 | -2.2786E+02 | 3.3624E+02 | -3.3268E+02 |
| 5 | 66.9059 | -5.1756E-01 | 8.1921E+00 | -7.6597E+01 | 4.2239E+02 | -1.5396E+03 | 3.8343E+03 | -6.3027E+03 |
| 6 | 0.0643 | -1.5813E-01 | -4.1133E+00 | 3.9209E+02 | -9.317E+03 | 1.2999E+05 | -1.1236E+06 | 5.9754E+06 |
| 7 | -42.0006 | -2.0165E+00 | 4.0507E+01 | -1.7716E+03 | 5.3228E+04 | -1.039E+06 | 1.2917E+07 | -9.8612E+07 |
| 8 | -1.6329 | -1.7883E+00 | 7.7916E+00 | 3.8408E+01 | -1.6927E+03 | 2.0158E+04 | -1.3355E+05 | 5.177E+05 |
| 9 | 10.7394 | -6.9094E-01 | 7.8189E+00 | -3.2611E+01 | 1.1301E+02 | -6.7054E+02 | 3.7244E+03 | -1.2121E+04 |
| 10 | 0 | 4.2795E-01 | 2.299E+00 | -2.2487E+01 | 2.7118E+02 | -1.71E+03 | 6.6864E+03 | -1.4846E+04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -3.9459E-04 | 1.6282E-05 |
| 2 | 1.3299E+02 | -3.3842E+01 |
| 3 | -6.7782E+01 | 1.6087E+01 |
| 4 | 1.9481E+02 | -4.9953E+01 |
| 5 | 6.123E+03 | -2.6439E+03 |
| 6 | -1.8003E+07 | 2.3801E+07 |
| 7 | 4.21E+08 | -7.6891E+08 |
| 8 | -1.0921E+06 | 9.6248E+05 |
| 9 | 2.0478E+04 | -1.419E+04 |
| 10 | 1.6782E+04 | -7.2767E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.6532 | mm | 0.012 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 0.6152 mm follows from the table.
