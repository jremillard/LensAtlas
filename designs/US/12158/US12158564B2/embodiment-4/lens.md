# Miniature camera lens, 5 elements, 2.295 mm

- lens: US12158564B2/embodiment-4
- source: US12158564B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.295
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.55
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.295 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.907 | 0.457 | 1.5444 / 55.95 | element 1, asphere |
| 2 | -4.711 | 0.215 | air | asphere |
| 3 | -1273.571 | 0.519 | 1.5444 / 55.95 | element 2, asphere |
| 4 | 2839.786 | 0.201 | air | asphere |
| 5 | -1.538 | 0.2 | 1.67 / 19.24 | element 3, asphere |
| 6 | -4.183 | 0.03 | air | asphere |
| 7 | -7.328 | 0.533 | 1.5444 / 55.95 | element 4, asphere |
| 8 | -0.959 | 0.03 | air | asphere |
| 9 | 0.674 | 0.333 | 1.5346 / 56.12 | element 5, asphere |
| 10 | 0.483 | 0.672 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.474 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -79.625 | -1.006E-03 | 1.1082E+00 | -3.6556E+01 | 4.8754E+02 | -3.9612E+03 | 2.0228E+04 | -6.3492E+04 |
| 2 | 44.98 | -2.8345E-01 | 2.5183E-01 | -3.2766E+00 | 2.3274E+01 | -9.6548E+01 | 2.2723E+02 | -2.3729E+02 |
| 3 | -99 | -4.3765E-01 | 1.3179E+00 | -1.3792E+01 | 8.5526E+01 | -3.5176E+02 | 9.3973E+02 | -1.5521E+03 |
| 4 | 199.96 | -6.2346E-01 | 1.4516E+00 | -3.2317E+00 | 2.2713E+00 | 5.1019E+00 | -1.4562E+01 | 1.3988E+01 |
| 5 | 1.1326 | -1.6113E+00 | 5.2215E+00 | -3.4673E+00 | -2.4846E+01 | 9.4669E+01 | -1.6638E+02 | 1.6395E+02 |
| 6 | -59.456 | -1.3134E+00 | 4.9309E+00 | -1.3118E+01 | 2.4192E+01 | -3.0133E+01 | 2.4657E+01 | -1.2497E+01 |
| 7 | -1.2657 | 6.3862E-01 | -1.3996E+00 | 2.0283E+00 | -2.0413E+00 | 1.4073E+00 | -6.3151E-01 | 1.6892E-01 |
| 8 | -2.3208 | 1.9297E-01 | 5.6643E-03 | 4.2551E-02 | -4.09E-01 | 6.4562E-01 | -4.6784E-01 | 1.7823E-01 |
| 9 | -2.2693 | -2.2769E-01 | 1.2687E-01 | -1.5524E-01 | 1.2006E-01 | -5.3544E-02 | 1.5401E-02 | -2.8884E-03 |
| 10 | -2.198 | -1.2752E-01 | 6.1817E-03 | 2.9006E-02 | -1.8977E-02 | 6.3799E-03 | -1.299E-03 | 1.6002E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.1208E+05 | -8.5312E+04 |
| 2 | -3.6466E+01 | 2.0261E+02 |
| 3 | 1.4324E+03 | -5.717E+02 |
| 4 | -5.2393E+00 | 3.5882E-01 |
| 5 | -8.6428E+01 | 1.8956E+01 |
| 6 | 3.495E+00 | -3.9958E-01 |
| 7 | -2.2724E-02 | 8.8527E-04 |
| 8 | -3.4792E-02 | 2.7542E-03 |
| 9 | 3.19E-04 | -1.5496E-05 |
| 10 | -1.0901E-05 | 3.1167E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.295 | mm | 0.00918 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
