# Wide-angle lens, 5 elements, 0.982 mm, f/1.8

- lens: US12791830B2/embodiment-6
- source: US12791830B2
- example: Embodiment 6, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 0.982
- f_number: 1.8
- half_field_deg: 97
- wavelength_um: 0.55
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 5
elements and 8 aspheric surfaces. The focal length is 0.982 mm at f/1.8, with a half field of 97
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.071 behind surface 7, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 97 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.298 | 0.798 | 1.895 / 33.83 | element 1 |
| 2 | 2.2 | 0.466 | air |  |
| 3 | 1.019 | 0.685 | 1.5444 / 55.82 | element 2, asphere |
| 4 | 0.619 | 1.44 | air | asphere |
| 5 | -4.4 | 0.743 | 1.6613 / 20.37 | element 3, asphere |
| 6 | -1.451 | 0.752 | air | asphere |
| 7 | 3.1 | 0.479 | 1.6613 / 20.37 | element 4, asphere |
| 8 | 1.167 | 0 | air | asphere |
| 9 | 1.167 | 1.053 | 1.5444 / 55.82 | element 5, asphere |
| 10 | -1.4 | 1.293 | air | asphere |
| 11 | infinity | 0.21 | 1.5233 / 54.52 |  |
| 12 | infinity | 0.119 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.0661 | 1.7594E-01 | -2.1299E-01 | 3.9976E-01 | -5.8386E-01 | 4.278E-01 | -1.7345E-01 | 4.0246E-02 |
| 4 | -1.6301 | 8.5295E-01 | -6.3563E-01 | 8.5861E-01 | -2.8702E+00 | 4.1012E+00 | -2.9438E+00 | 1.1485E+00 |
| 5 | -10.174 | 6.5055E-02 | -6.3591E-02 | 1.8574E-01 | -2.8795E-01 | 2.2571E-01 | -7.4133E-02 | -5.31E-03 |
| 6 | -4.3138 | -1.2718E-02 | -8.5906E-03 | 7.8832E-02 | -2.0409E-01 | 2.8369E-01 | -2.2561E-01 | 1.0441E-01 |
| 7 | -10.038 | 3.2471E-01 | -8.2778E-02 | -4.8041E+00 | 3.7103E+01 | -1.745E+02 | 5.6064E+02 | -1.1705E+03 |
| 8 | -1.2002 | 9.7354E-01 | 5.3566E-01 | -4.47E+00 | 1.9444E+01 | -9.8074E+01 | 3.1089E+02 | -5.6309E+02 |
| 9 | -1.2002 | 9.7354E-01 | 5.3566E-01 | -4.47E+00 | 1.9444E+01 | -9.8074E+01 | 3.1089E+02 | -5.6309E+02 |
| 10 | -5.423 | -3.6181E-02 | -9.5346E-01 | 5.1921E+00 | -1.9812E+01 | 5.7331E+01 | -1.1211E+02 | 1.3244E+02 |

| surface | A18 | A20 |
|---|---|---|
| 3 | -5.034E-03 | 2.6407E-04 |
| 4 | -2.3269E-01 | 1.9068E-02 |
| 5 | 9.2563E-03 | -1.6142E-03 |
| 6 | -2.6492E-02 | 2.8864E-03 |
| 7 | 1.4305E+03 | -8.0034E+02 |
| 8 | 5.3152E+02 | -1.9188E+02 |
| 9 | 5.3152E+02 | -1.9188E+02 |
| 10 | -8.3004E+01 | 2.0704E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.982 | mm | 0.00393 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Image height 1.472 mm (half of the printed image circle).
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
