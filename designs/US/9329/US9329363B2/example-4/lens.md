# Miniature camera lens, 5 elements, 3.877 mm, f/2.3

- lens: US9329363B2/example-4
- source: US9329363B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.877
- f_number: 2.3
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.877 mm at f/2.3, with a half field of 38.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.035 | air | stop |
| 2 | 1.95703 | 0.8 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -2.98554 | 0.1 | air | asphere |
| 4 | -6.86179 | 0.267 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 4.42084 | 0.491 | air | asphere |
| 6 | -1.46851 | 0.495 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -1.046 | 0.104 | air | asphere |
| 8 | -38.65402 | 0.47 | 1.63351 / 23.63 | element 4, asphere |
| 9 | -39.24884 | 0.176 | air | asphere |
| 10 | 8.61549 | 0.539 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.49493 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|
| 2 | -9.5628238 | 6.5809506E-05 | 8.3741444E-01 | -2.786105E+00 | 4.0739611E+00 | -2.9639653E+00 | 7.3680896E-01 |
| 3 | 6.724518 | -3.6925249E-02 | 3.1350828E-01 | -2.1349955E+00 | 4.2438681E+00 | -3.6361367E+00 | 1.1782521E+00 |
| 4 | -14.232516 | 7.4553694E-02 | 6.4734239E-02 | -1.4314578E+00 | 2.6487505E+00 | -1.7294823E+00 | 4.1662066E-01 |
| 5 | -21.00001 | 2.2013896E-01 | -3.4522705E-01 | 5.4780515E-01 | -8.3625802E-01 | 7.8516831E-01 | -2.3116403E-01 |
| 6 | -2.6547821 | -4.3510369E-02 | 1.3459434E-02 | 4.3218524E-01 | -6.0559181E-01 | 3.6011428E-01 | -9.8393621E-02 |
| 7 | -4.5321781 | -2.7455675E-01 | 3.017938E-01 | 9.7120252E-02 | -3.6858206E-01 | 4.1360757E-01 | -1.6556455E-01 |
| 8 | 5.4312507 | 1.7181383E-01 | -3.7181693E-01 | 4.7744717E-01 | -3.963072E-01 | 1.7673015E-01 | -3.130684E-02 |
| 9 | 10.87656 | 1.6370683E-02 | -1.7251575E-01 | 3.5640187E-01 | -3.1775946E-01 | 1.2882921E-01 | -1.9495706E-02 |
| 10 | 7.4383103 | -1.5895486E-01 | -9.851495E-02 | 3.5270913E-01 | -2.6657744E-01 | 8.7252496E-02 | -1.086363E-02 |
| 11 | -5.5801761 | -2.0711001E-01 | 2.0908342E-01 | -9.7984744E-02 | 2.347996E-02 | -2.2144155E-03 | -7.5807955E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.877 | mm | 0.0155 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.178 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
