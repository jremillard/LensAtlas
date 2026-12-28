# Camera lens, 7 elements, 6.84 mm, f/1.98

- lens: US9606338B2/example-2
- source: US9606338B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.84
- f_number: 1.98
- half_field_deg: 44.06
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 7
elements and 7 aspheric surfaces. The focal length is 6.84 mm at f/1.98, with a half field of 44.06
degrees.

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
- Half field: 44.06 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -52.9991 | 0.5 | 1.851348 / 40.1 | element 1, asphere |
| 2 | 8.125 | 3.3 | air | asphere |
| 3 | 16.9207 | 2.2 | 1.945945 / 17.98 | element 2, asphere |
| 4 | 47.7272 | 17.82 | air | asphere |
| 5 | infinity | 1.1 | air | stop |
| 6 | 9.4431 | 3.4 | 1.743198 / 49.29 | element 3, asphere |
| 7 | 2500 | 0.1 | air | asphere |
| 8 | 11.5419 | 2.41 | 1.592824 / 68.63 | element 4 |
| 9 | -39.0415 | 0.5 | 1.72825 / 28.46 | element 5 |
| 10 | 6.6598 | 1.35 | air |  |
| 11 | -100.9296 | 1.7 | 1.496999 / 81.54 | element 6 |
| 12 | -15.4593 | 5.56 | air |  |
| 13 | 46.4784 | 2.6 | 1.568672 / 58.5 | element 7, asphere |
| 14 | -22.7271 | 6.45 | air |  |
| 15 | infinity | 1.12 | 1.516798 / 64.2 |  |
| 16 | infinity | 0.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.999999 | 7.486471E-04 | -2.911609E-04 | 1.060606E-04 | 7.209415E-05 | -6.906674E-05 | 1.882875E-05 | -1.236787E-06 |
| 2 | -0.738947 | 1.129775E-03 | -8.39799E-04 | 4.265837E-04 | -4.127528E-05 | -4.516518E-05 | 1.704739E-05 | -2.566611E-06 |
| 3 | -0.0000124 | -7.231236E-06 | -6.903397E-07 | -1.090318E-07 | -8.468728E-09 | -3.960143E-10 | -2.512127E-11 | -5.837219E-12 |
| 4 | 0.000000999999999918 | -6.857073E-06 | -1.076369E-06 | -2.412586E-08 | -2.846469E-09 | -1.233868E-09 | -2.347022E-10 | -3.203443E-11 |
| 6 | 0.212951 | -5.891375E-04 | 1.11613E-03 | -1.096184E-03 | 5.078767E-04 | -8.816242E-05 | -1.375768E-05 | 6.259443E-06 |
| 7 | 0.035772 | -8.832702E-04 | 1.830137E-03 | -1.322661E-03 | 1.511184E-04 | 5.200416E-04 | -4.25492E-04 | 1.575748E-04 |
| 13 | 0.999766 | -8.300961E-04 | 7.152939E-04 | -4.555151E-04 | 1.495108E-04 | -2.154164E-05 | -1.317028E-06 | 8.044293E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -3.799657E-07 | 9.819393E-08 | -1.211835E-08 | 1.27834E-09 | -1.251811E-10 | 7.87696E-12 | -2.079792E-13 |
| 2 | 1.479805E-07 | 3.741438E-08 | -5.444271E-09 | -3.320578E-09 | 1.09903E-09 | -1.227403E-10 | 4.827527E-12 |
| 3 | -1.421294E-12 | -2.782103E-13 | -4.715069E-14 | -7.274081E-15 | -1.047114E-15 | -1.411615E-16 | -1.759698E-17 |
| 4 | -3.64556E-12 | -3.608639E-13 | -3.05681E-14 | -1.995243E-15 | -6.065962E-17 | 5.135121E-18 | -1.98615E-19 |
| 6 | 2.589734E-07 | -2.358466E-07 | -3.340705E-08 | 1.881873E-08 | -1.966224E-09 | 5.523252E-12 | 5.853581E-12 |
| 7 | -2.880712E-05 | 8.20369E-07 | 8.580585E-07 | -2.340035E-07 | 3.439114E-08 | -3.019039E-09 | 1.203736E-10 |
| 13 | -5.953897E-08 | -2.251138E-09 | -8.786291E-10 | 2.107203E-10 | 4.242001E-12 | -2.741833E-12 | 1.346746E-13 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 |
| 3 | -1.938062E-18 | -1.622517E-19 | -1.815798E-21 | 3.56506E-21 |
| 4 | -6.205448E-19 | -2.459332E-19 | -6.917066E-20 | -1.656471E-20 |
| 6 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 |
| 13 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.84 | mm | 0.0274 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
