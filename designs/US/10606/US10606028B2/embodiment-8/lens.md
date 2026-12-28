# Wide-angle lens, 6 elements, 1.079 mm, f/1.6

- lens: US10606028B2/embodiment-8
- source: US10606028B2
- example: Embodiment 8, TABLE-US-00020 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.079
- f_number: 1.6
- half_field_deg: 51
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Wide-angle lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 1.079 mm at f/1.6, with a half field
of 51 degrees.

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
- Half field: 51.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.646617 | 0.297505 | 1.535218 / 56.11525 | element 1, asphere |
| 2 | 0.615294 | 1.045613 | air | asphere |
| 3 | 4.093272 | 0.69819 | 1.650958 / 21.51361 | element 2, asphere |
| 4 | -23.4825 | 0.181033 | air | asphere |
| 5 | infinity | -0.02103 | air | stop |
| 6 | 1.622384 | 0.671902 | 1.535218 / 56.11525 | element 3, asphere |
| 7 | -1.56003 | 0.19213 | air | asphere |
| 8 | -2.08248 | 0.239584 | 1.650958 / 21.51361 | element 4, asphere |
| 9 | 2.051802 | 0.064112 | air | asphere |
| 10 | 1.778855 | 0.864169 | 1.690034 / 52.75338 | element 5, asphere |
| 11 | -1.77886 | 0.06284 | air | asphere |
| 12 | 1293.641 | 0.367599 | 1.650958 / 21.51361 | element 6, asphere |
| 13 | 13.15106 | 0.497214 | air | asphere |
| 14 | infinity | 0.21 | 1.523303 / 54.5172 |  |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -5.20329 | -2.0890496E-02 | -8.547E-05 | 3.81573E-04 |
| 2 | -0.88363 | 1.1019998E-01 | 6.8397641E-02 | -8.1337389E-02 |
| 3 | 2.730225 | -5.424443E-03 | 2.9410171E-02 | -3.664276E-03 |
| 4 | 0 | -6.7845007E-02 | 1.9521867E-01 | -2.9388145E-02 |
| 6 | -2.18648 | -5.8733689E-02 | 2.5167846E-01 | -1.354347E-01 |
| 7 | -1.27429 | 3.1564678E-02 | -2.3215176E-02 | -3.3612758E-02 |
| 8 | -14.6866 | -4.813096E-02 | -1.5556483E-02 | -2.4700985E-01 |
| 9 | -10.2337 | 1.6957704E-01 | -2.5374781E-01 | 1.4029061E-01 |
| 10 | -1.05833 | -2.2430788E-02 | -1.0922089E-02 | 1.5713401E-02 |
| 11 | -1.05833 | 2.2430788E-02 | 1.0922089E-02 | -1.5713401E-02 |
| 12 | 1822571 | -2.7177759E-01 | 1.7454504E-01 | -6.6384522E-02 |
| 13 | -19.1277 | -1.6850935E-01 | 1.9919815E-01 | -3.6024266E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0787 | mm | 0.006 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
