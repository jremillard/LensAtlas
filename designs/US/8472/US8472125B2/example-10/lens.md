# Zoom lens, 6 elements, 3.762 to 10.268 mm, f/2.88 to 5.17

- lens: US8472125B2/example-10
- source: US8472125B2
- example: Example 10, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.762 to 10.268
- f_number: 2.88 to 5.17
- half_field_deg: 43.57 to 21.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable power optical system, imaging
device, and digital device". It has 6 elements and 10 aspheric surfaces. The focal length is 3.762
to 10.268 mm at f/2.88 to 5.17, with a half field of 43.57 to 21.79 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.18515 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d13 |
|---|---|---|---|---|---|---|
| 1 | 3.762 | 2.88 | 43.572 | 4.961 | 0.452 | 0.102 |
| 2 | 7.294 | 4.278 | 21.786 | 1.985 | 0.762 | 2.74 |
| 3 | 10.268 | 5.171 | 21.786 | 0.646 | 1.362 | 3.46 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.2351 | 0.7 | 1.74329 / 49.32 | element 1, asphere |
| 2 | 2.7879 | d2 | air | asphere |
| 3 | 2.9657 | 1.9092 | 1.58912 / 61.24 | element 2, asphere |
| 4 | -9.5923 | 0.8658 | air | asphere |
| 5 | 5 | 0.3703 | air |  |
| 6 | 26.9866 | 1.3709 | 1.59201 / 67.02 | element 3, asphere |
| 7 | -2.97 | d7 | air | asphere |
| 8 | -2.813 | 0.6 | 1.99683 / 20.82 | element 4, asphere |
| 9 | -136.6789 | 0.5773 | air |  |
| 10 | -9.3166 | 0.7496 | 1.74926 / 24.52 | element 5, asphere |
| 11 | -12.335 | 1.1741 | air |  |
| 12 | 12.4606 | 1.8106 | 1.98996 / 21.15 | element 6, asphere |
| 13 | -1445.888 | d13 | air | asphere |
| 14 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.21776E-03 | -1.66415E-04 | -5.21394E-06 | 3.5002E-07 |
| 2 | 0 | 5.09199E-03 | -6.11707E-05 | 1.64833E-04 | -3.51411E-05 |
| 3 | 0 | -2.3692E-03 | 8.39052E-05 | -2.64407E-05 | -1.59758E-05 |
| 4 | 0 | 4.4302E-03 | 1.43378E-04 | -2.77549E-04 | 2.71469E-05 |
| 6 | 0 | -6.43075E-03 | -1.50037E-02 | 8.24496E-03 | -4.07997E-03 |
| 7 | 0 | -1.22504E-02 | -4.46868E-03 | 1.52961E-03 | -6.58218E-04 |
| 8 | 0 | -2.52125E-02 | 6.45131E-03 | 5.13176E-04 | -3.14722E-04 |
| 10 | 0 | 1.57E-02 | -5.50692E-03 | 5.54627E-04 | -6.39857E-05 |
| 12 | 0 | -4.88553E-03 | 2.03789E-04 | 1.10458E-05 | -7.98793E-07 |
| 13 | 0 | -2.66149E-03 | -8.67757E-05 | 1.38722E-05 | -4.87221E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.762 | mm | 0.015 | printed | lens table of Example 10 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.6 | mm | 0.051 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 7.294 | mm | 0.0292 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 10.268 | mm | 0.0411 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
