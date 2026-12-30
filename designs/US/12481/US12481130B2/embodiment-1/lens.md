# Camera lens, 7 elements, 4.735 mm, f/1.62

- lens: US12481130B2/embodiment-1
- source: US12481130B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.735
- f_number: 1.62
- half_field_deg: 39.51
- wavelength_um: 0.55
- reading: program

## Description

A camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has 7
elements and 14 aspheric surfaces. The focal length is 4.735 mm at f/1.62, with a half field of
39.51 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.555 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.51 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.084 | 0.809 | 1.545 / 55.81 | element 1, asphere |
| 2 | 12.064 | 0.196 | air | asphere |
| 3 | 13.483 | 0.24 | 1.67 / 19.39 | element 2, asphere |
| 4 | 4.236 | 0.268 | air | asphere |
| 5 | 6.29 | 0.24 | 1.67 / 19.39 | element 3, asphere |
| 6 | 6.496 | 0.241 | air | asphere |
| 7 | 21.26 | 0.534 | 1.545 / 55.81 | element 4, asphere |
| 8 | 16.733 | 0.159 | air | asphere |
| 9 | 5.201 | 0.4 | 1.5661 / 37.71 | element 5, asphere |
| 10 | 4.597 | 0.255 | air | asphere |
| 11 | 2.591 | 0.593 | 1.545 / 55.81 | element 6, asphere |
| 12 | -10.715 | 0.669 | air | asphere |
| 13 | -5.065 | 0.39 | 1.5346 / 55.69 | element 7, asphere |
| 14 | 2.807 | 0.204 | air | asphere |
| 15 | infinity | 0.21 | 1.5163 / 64.14 |  |
| 16 | infinity | 0.481 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -7.7121E-04 | 7.76E-03 | -1.7288E-02 | 2.0541E-02 | -1.3409E-02 | 4.533E-03 | -6.5274E-04 |
| 2 | 0 | -1.9648E-02 | 2.7868E-02 | -3.5469E-02 | 3.4202E-02 | -2.2505E-02 | 8.6912E-03 | -1.7094E-03 |
| 3 | 0 | -5.1873E-02 | 8.2424E-02 | -7.3583E-02 | 5.874E-02 | -4.1364E-02 | 2.2282E-02 | -6.9494E-03 |
| 4 | 0 | -5.5089E-02 | 1.0575E-01 | -1.2989E-01 | 1.5191E-01 | -1.4339E-01 | 9.5205E-02 | -3.7699E-02 |
| 5 | 0 | -6.1896E-02 | 1.875E-02 | -6.3262E-02 | 1.1948E-01 | -1.3685E-01 | 8.1725E-02 | -2.19E-02 |
| 6 | 0 | -4.2185E-02 | 1.4744E-02 | -5.0038E-02 | 1.1409E-01 | -1.6107E-01 | 1.4345E-01 | -8.1956E-02 |
| 7 | 0 | -4.7329E-02 | 1.1345E-01 | -3.9517E-01 | 8.2102E-01 | -1.0775E+00 | 8.9449E-01 | -4.5668E-01 |
| 8 | 0 | -1.3342E-01 | 1.4866E-01 | -1.7122E-01 | 8.7126E-02 | 4.5407E-03 | -3.2908E-02 | 1.9601E-02 |
| 9 | 0 | -2.246E-01 | 2.4253E-01 | -1.9642E-01 | 8.1349E-02 | -1.7321E-02 | 5.4808E-03 | -2.759E-03 |
| 10 | 0 | -2.543E-01 | 1.7432E-01 | -8.2011E-02 | 1.881E-02 | -5.2248E-03 | 5.0961E-03 | -2.2756E-03 |
| 11 | -0.20475 | -6.5755E-02 | -3.2238E-02 | 4.5613E-02 | -1.8104E-02 | -6.0735E-03 | 7.8504E-03 | -2.9765E-03 |
| 12 | 0 | 1.0789E-01 | -1.3227E-01 | 9.816E-02 | -4.6443E-02 | 1.3553E-02 | -2.4159E-03 | 2.561E-04 |
| 13 | 0 | -7.8966E-02 | -4.2184E-02 | 4.7281E-02 | -1.6115E-02 | 2.947E-03 | -3.2196E-04 | 2.1088E-05 |
| 14 | -0.44508 | -1.097E-01 | 2.0389E-02 | 1.0527E-03 | -1.8164E-03 | 5.3084E-04 | -8.4306E-05 | 7.8275E-06 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 1.1491E-04 | 0 |
| 3 | 9.2066E-04 | 0 |
| 4 | 7.0234E-03 | 0 |
| 5 | 1.9297E-03 | 0 |
| 6 | 2.8461E-02 | -4.4839E-03 |
| 7 | 1.3022E-01 | -1.5735E-02 |
| 8 | -5.4037E-03 | 6.1801E-04 |
| 9 | 6.805E-04 | -5.9584E-05 |
| 10 | 4.2428E-04 | -2.8803E-05 |
| 11 | 5.2797E-04 | -3.6606E-05 |
| 12 | -1.4817E-05 | 3.5949E-07 |
| 13 | -7.66E-07 | 1.1888E-08 |
| 14 | -3.9531E-07 | 8.3481E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.735 | mm | 0.0189 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A_18 of surface 9 is printed 4.2428E-04, the same number as A_18 of surface 10 in the next row, so
  it was copied by mistake. The value here, 6.805E-04, is calculated: a fit of this one number makes
  the lens sharp (the spot at half the field shrinks from 0.8 mm to 0.1 mm at the full opening and
  to 2 µm at 80 percent of it).
- Damaged numbers of the aspheric table in the text, read as they must be: surface 3, "82424E-02" as
  0.082424; surface 6, "-8.195.6E-02" as -0.081956; surface 14, "-4..4508E-01" as -0.44508; surface
  14, "-3:9531E-07" as -3.9531e-07.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
