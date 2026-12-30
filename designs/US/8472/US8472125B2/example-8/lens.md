# Zoom lens, 5 elements, 3.469 to 9.482 mm, f/2.88 to 5.06

- lens: US8472125B2/example-8
- source: US8472125B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.469 to 9.482
- f_number: 2.88 to 5.06
- half_field_deg: 47.3 to 23.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable power optical system, imaging
device, and digital device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.469
to 9.482 mm at f/2.88 to 5.06, with a half field of 47.3 to 23.65 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1942 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d11 |
|---|---|---|---|---|---|---|
| 1 | 3.469 | 2.88 | 47.295 | 4.945 | 0.45 | 0.308 |
| 2 | 6.751 | 4.225 | 23.6475 | 1.954 | 0.766 | 2.961 |
| 3 | 9.482 | 5.062 | 23.6475 | 0.644 | 1.39 | 3.636 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.0357 | 0.7 | 1.74329 / 49.32 | element 1, asphere |
| 2 | 2.65 | d2 | air | asphere |
| 3 | 3.0069 | 1.7119 | 1.58912 / 61.24 | element 2, asphere |
| 4 | -14.269 | 0.9102 | air | asphere |
| 5 | 5 | 0.3884 | air |  |
| 6 | 15.1698 | 1.4435 | 1.59201 / 67.02 | element 3, asphere |
| 7 | -2.8072 | d7 | air | asphere |
| 8 | -2.5624 | 0.6 | 1.82114 / 24.05 | element 4, asphere |
| 9 | 43.7239 | 2.1862 | air | asphere |
| 10 | 13.3396 | 1.4254 | 1.82114 / 24.05 | element 5, asphere |
| 11 | -46.2959 | d11 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.06344E-03 | -1.77768E-04 | -5.00332E-06 | 3.96545E-07 |
| 2 | 0 | 4.67428E-03 | -1.87404E-04 | 2.19124E-04 | -4.92291E-05 |
| 3 | 0 | -1.52289E-03 | 1.42892E-04 | -5.51317E-05 | -1.82257E-05 |
| 4 | 0 | 3.4927E-03 | 5.8806E-05 | -3.65148E-04 | 4.01074E-05 |
| 6 | 0 | -9.5499E-03 | -1.82411E-02 | 1.11116E-02 | -5.45217E-03 |
| 7 | 0 | -1.0804E-02 | -5.8541E-03 | 2.26914E-03 | -8.34719E-04 |
| 8 | 0 | -1.70307E-02 | 1.19198E-02 | -1.3432E-03 | -3.05345E-04 |
| 9 | 0 | -5.03318E-03 | 8.86177E-03 | -1.98253E-03 | 1.32628E-04 |
| 10 | 0 | -1.17859E-03 | 1.03235E-04 | -6.24704E-06 | -2.70616E-08 |
| 11 | 0 | -6.19518E-04 | -4.56551E-05 | 6.41247E-06 | -5.35658E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.469 | mm | 0.0139 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.806 | mm | 0.006 | printed | lens table of Example 8 in text.md |
| ih_1 | image height of the chief ray, magnitude | 47.295 deg, position 1 | 3.57 | mm | 0.0714 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 6.751 | mm | 0.027 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 9.482 | mm | 0.0379 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
