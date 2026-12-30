# Camera lens, 11 elements, 26.53 mm

- lens: US9151937B2/table-5
- source: US9151937B2
- example: TABLE-US-00005 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 26.53
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Optical system and optical instrument, image
pickup apparatus, and image pickup system using the same". It has 11 elements and 22 aspheric
surfaces. The focal length is 26.53 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 11.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 156.483 | 2.97 | 1.53368 / 55.90 | element 1, asphere |
| 2 | -4.185 | 0.64 | air | asphere |
| 3 | 5.631 | 2.24 | 1.63490 / 22.53 | element 2, asphere |
| 4 | 2.482 | 2.06 | air | asphere |
| 5 | -12.289 | 1.26 | 1.53368 / 55.90 | element 3, asphere |
| 6 | -10.692 | 0.3 | air | asphere |
| 7 | 749.711 | 0.75 | 1.61417 / 26.36 | element 4, asphere |
| 8 | 20.875 | 0.91 | air | asphere |
| 9 | 9.307 | 1.21 | 1.53368 / 55.90 | element 5, asphere |
| 10 | -1637.972 | 0.05 | air | asphere |
| 11 | infinity | 0.05 | air | stop |
| 12 | 1637.972 | 1.21 | 1.53368 / 55.90 | element 6, asphere |
| 13 | -9.307 | 0.36 | air | asphere |
| 14 | -16.779 | 1.62 | 1.61417 / 29.34 | element 7, asphere |
| 15 | -107.079 | 0.1 | air | asphere |
| 16 | 10.692 | 1.26 | 1.53368 / 55.90 | element 8, asphere |
| 17 | 12.289 | 2.12 | air | asphere |
| 18 | -6.330 | 2.13 | 1.63490 / 23.88 | element 9, asphere |
| 19 | -4.032 | 0.2 | air | asphere |
| 20 | -3.868 | 1.91 | 1.58366 / 31.95 | element 10, asphere |
| 21 | 11.399 | 1.3 | air | asphere |
| 22 | 4.898 | 4.02 | 1.53368 / 55.90 | element 11, asphere |
| 23 | -20.043 | 18.15 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -9921.522 | 5.99647E-04 | -2.35081E-05 | -3.20796E-07 |
| 2 | -3.735 | -2.9484E-05 | -9.87589E-06 | -3.04656E-07 |
| 3 | -1.357 | -7.07427E-04 | 1.47946E-06 | 1.15313E-07 |
| 4 | -2.659 | -7.98462E-04 | -2.43747E-05 | 5.79988E-07 |
| 5 | -40.369 | 1.4242E-04 | -3.86408E-05 | 7.11239E-06 |
| 6 | -10.478 | 1.17511E-03 | -2.78573E-04 | 1.44945E-05 |
| 7 | -2.268 | -1.1408E-04 | -1.2406E-04 | -2.30974E-06 |
| 8 | -31.531 | 4.20068E-04 | 7.16535E-05 | -5.41984E-06 |
| 9 | -8.721 | -3.04856E-04 | 1.03002E-05 | 0 |
| 10 | -9998.897 | -9.87805E-04 | 0 | 0 |
| 12 | -9998.897 | 9.87805E-04 | 0 | 0 |
| 13 | -8.721 | 3.04856E-04 | -1.03002E-05 | 0 |
| 14 | -70.427 | 1.69673E-04 | -2.70114E-05 | 1.08912E-07 |
| 15 | -9997.91 | 1.71452E-03 | 1.19083E-04 | -3.69775E-06 |
| 16 | -10.478 | -1.17511E-03 | 2.78573E-04 | -1.44945E-05 |
| 17 | -40.369 | -1.4242E-04 | 3.86408E-05 | -7.11239E-06 |
| 18 | -2.482 | 4.04572E-04 | -8.29704E-05 | 0 |
| 19 | -1.068 | 2.63204E-03 | -1.24324E-04 | 0 |
| 20 | -2.596 | 3.85952E-03 | -1.23399E-04 | 0 |
| 21 | -50.829 | 9.71515E-04 | -1.03384E-05 | 0 |
| 22 | -5.617 | -9.26264E-05 | -1.51831E-05 | 2.25669E-07 |
| 23 | -1 | -4.00926E-04 | -3.90604E-06 | -5.44114E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.53 | mm | 0.106 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 7 micrometers (rms). Rays at the edge of
  the full aperture do not meet: the aspheric terms are printed with few digits or the aperture is
  smaller in use.
