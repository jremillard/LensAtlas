# Miniature camera lens, 5 elements, 1.795 mm, f/2.8

- lens: US9046639B2/embodiment-5
- source: US9046639B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.795
- f_number: 2.8
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Slim lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 1.795 mm at f/2.8, with a half field
of 41.5 degrees.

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
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.97938 | 0.199 | 1.535 / 56.1 | element 1, asphere |
| 2 | 0.87561 | 0.78 | air | asphere |
| 3 | 0.79585 | 0.29 | 1.535 / 56.1 | element 2, asphere |
| 4 | 5.32183 | 0.08 | air | asphere |
| 5 | infinity | 0.242 | air | stop |
| 6 | -2.55574 | 0.16 | 1.614 / 25.6 | element 3, asphere |
| 7 | 3.75814 | 0.016 | air | asphere |
| 8 | 2.94552 | 0.755 | 1.485 / 84.2 | element 4, asphere |
| 9 | -0.82617 | 0.354 | air | asphere |
| 10 | 1.19189 | 0.287 | 1.535 / 56.1 | element 5, asphere |
| 11 | 0.616 | 0.278 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.1 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.22647 | 7.00574E-02 | -3.82304E-02 | 1.41902E-01 | -9.42417E-02 | -9.11057E-02 | 1.61223E-01 | -6.1996E-02 |
| 2 | 0 | 3.62545E-02 | -2.27435E-01 | 1.0756E+00 | -1.15915E+00 | -4.55816E-02 | 1.81374E-01 | 2.14491E+00 |
| 3 | 0 | 1.71868E-01 | -2.66885E-02 | 7.94102E+00 | -1.70676E+01 | 7.39468E+00 | 1.78491E+01 | 1.14498E+03 |
| 4 | 25.2478 | 1.48814E-01 | 3.89027E-01 | 6.50316E+00 | -8.52154E+00 | 1.31915E+01 | 1.18607E+02 | 2.91138E+03 |
| 6 | 0 | -9.0436E-01 | -2.3146E-01 | 6.75566E-01 | -1.07328E+01 | 8.45393E+00 | 9.25065E+01 | -4.61568E+02 |
| 7 | -35.9378 | -2.8269E-01 | 6.28344E-01 | -2.00508E-01 | 8.04516E-01 | -3.13176E-01 | -1.60531E+00 | -5.80542E+00 |
| 8 | 0 | 9.13976E-02 | 1.68068E-01 | -4.98559E-02 | 7.01687E-03 | -2.5698E-01 | 2.25395E-01 | 4.28616E-01 |
| 9 | -1.94849 | -3.01258E-01 | 5.3449E-01 | -2.72308E-01 | 2.0699E-01 | 4.75907E-01 | 7.54172E-02 | -6.81176E-02 |
| 10 | -16.1189 | -5.88825E-01 | 3.41816E-01 | 7.04064E-02 | -1.41575E-01 | -8.83004E-02 | 4.35925E-03 | 5.99481E-02 |
| 11 | -4.52064 | -3.70194E-01 | 2.82057E-01 | -1.36599E-01 | 1.45296E-02 | 4.26998E-03 | -5.99459E-04 | 4.17912E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.795 | mm | 0.00718 | printed | lens table of Embodiment 5 in text.md |
| f_element1 | focal length of element 1 in air |  | -3.121058 | mm | 0.025 | printed | lens table of Embodiment 5 in text.md |
| f_element2 | focal length of element 2 in air |  | 1.704792 | mm | 0.0136 | printed | lens table of Embodiment 5 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.420195 | mm | 0.0114 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface with power |  | 1.088 | mm | 0.015 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
