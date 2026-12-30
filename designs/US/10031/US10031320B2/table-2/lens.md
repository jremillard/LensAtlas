# Miniature camera lens, 6 elements, 4 mm, f/1.869

- lens: US10031320B2/table-2
- source: US10031320B2
- example: Table 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 1.869
- half_field_deg: 33.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Optical camera lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4 mm at f/1.869, with a half field of 33.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.254 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.41527 | 0.615 | 1.5441 / 56.12 | element 1, asphere |
| 2 | 8.59299 | 0.107 | air | asphere |
| 3 | 30.82747 | 0.247 | 1.651 / 21.51 | element 2, asphere |
| 4 | 4.30034 | 0.231 | air | asphere |
| 5 | 7.90033 | 0.388 | 1.5441 / 56.12 | element 3, asphere |
| 6 | -9.72409 | 0.436 | air | asphere |
| 7 | -1.66949 | 0.247 | 1.651 / 21.51 | element 4, asphere |
| 8 | -2.38997 | 0.035 | air | asphere |
| 9 | 4.37826 | 0.34 | 1.5441 / 56.12 | element 5, asphere |
| 10 | -3.80985 | 0.249 | air | asphere |
| 11 | -1.67489 | 0.39 | 1.5352 / 56.12 | element 6, asphere |
| 12 | 6.12142 | 0.2 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.609 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.053 | 6.6057E-02 | 5.464E-02 | -2.828E-01 | 6.8062E-01 | -8.6535E-01 | 5.0496E-01 | -1.1589E-01 |
| 2 | 59.612 | -1.1656E-01 | 2.991E-02 | 2.1219E-01 | -4.7271E-01 | 1.9695E-01 | 1.6556E-01 | -1.1695E-01 |
| 3 | 100.13 | -1.7474E-01 | 3.4556E-01 | -1.8715E-01 | -6.2346E-02 | -1.2913E-01 | 4.5961E-01 | -2.4227E-01 |
| 4 | -3.3348 | -1.13E-01 | 3.0884E-01 | -1.7186E-01 | -1.4637E-01 | 2.6331E-01 | -2.3598E-02 | -5.379E-02 |
| 5 | -47.376 | -8.7812E-02 | 1.601E-03 | -1.0095E-01 | 1.1486E-01 | -2.7895E-02 | -1.0069E-01 | 3.1066E-02 |
| 6 | 25.284 | -4.2172E-02 | -6.6776E-02 | -1.3635E-01 | 1.8399E-01 | -1.2846E-01 | 4.9992E-03 | 6.5972E-03 |
| 7 | -15.533 | -6.0105E-02 | 1.0171E-01 | -5.0543E-01 | 5.4676E-01 | -5.1659E-01 | 3.7457E-01 | -2.6456E-01 |
| 8 | -2.3592 | -2.2738E-02 | -3.818E-02 | 6.8981E-02 | -1.0922E-01 | 7.1579E-02 | -4.6758E-02 | 2.1943E-02 |
| 9 | -18.628 | -3.3555E-01 | 3.5099E-02 | -7.5204E-03 | -9.6258E-03 | 7.319E-03 | 8.216E-03 | -4.9895E-03 |
| 10 | -87.998 | -3.3825E-02 | -3.926E-02 | 2.2246E-02 | -4.2054E-03 | 1.8736E-03 | -6.2953E-04 | -8.5216E-06 |
| 11 | -3.6077 | 4.6337E-02 | -2.1763E-02 | 8.1098E-03 | -7.9336E-04 | -1.5017E-04 | -1.3941E-05 | 8.6157E-06 |
| 12 | -113.03 | -3.6199E-02 | -1.1371E-02 | 6.5203E-03 | -1.4905E-03 | 2.2246E-04 | -3.1679E-05 | 2.6267E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.051 | printed | lens table of Table 2 in text.md |
| ih | image height of the chief ray, magnitude | 33.2 deg | 2.619 | mm | 0.0786 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
