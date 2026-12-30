# Zoom lens, 11 elements, 5.025 to 14.591 mm, f/2.86 to 3.54

- lens: US6985301B2/embodiment-5
- source: US6985301B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.025 to 14.591
- f_number: 2.86 to 3.54
- half_field_deg: 32.8 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 11 elements and 4 aspheric
surfaces. The focal length is 5.025 to 14.591 mm at f/2.86 to 3.54, with a half field of 32.8 to
11.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d14 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.02489 | 2.8637 | 32.8 | 13.09065 | 1.08532 | 1.4983 | 6.25187 | 2.98313 | 0.9988 |
| 2 | 8.70228 | 2.954 | 18.3 | 6.92383 | 7.23276 | 1.58181 | 7.19284 | 1.97062 | 0.99552 |
| 3 | 14.5911 | 3.5434 | 11.6 | 1.49503 | 12.68085 | 8.24855 | 1.29853 | 1.18651 | 0.99868 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.5132 | 10.8 | 1.5254 / 56.25 | element 1, asphere |
| 2 | infinity | 0.5 | air |  |
| 3 | 534.146 | 0.7 | 1.7432 / 49.34 | element 2, asphere |
| 4 | 9 | 2.2 | 1.84666 / 23.78 | element 3 |
| 5 | 25.4736 | d5 | air |  |
| 6 | -26.2943 | 1.5631 | 1.72916 / 54.68 | element 4 |
| 7 | -11.3423 | 0.15 | air |  |
| 8 | 9.2254 | 2.4901 | 1.58313 / 59.38 | element 5, asphere |
| 9 | -14.702 | 0.7 | 1.84666 / 23.78 | element 6 |
| 10 | 83.9613 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -9.216 | 0.7 | 1.51742 / 52.43 | element 7 |
| 13 | 6.5013 | 1.4 | 1.7725 / 49.6 | element 8 |
| 14 | 33.6122 | d14 | air |  |
| 15 | -79.6503 | 1.5971 | 1.72916 / 54.68 | element 9 |
| 16 | -12.6716 | 0.15 | air |  |
| 17 | 9.645 | 2.4915 | 1.58313 / 59.38 | element 10, asphere |
| 18 | -21.2876 | 0.7 | 1.84666 / 23.78 | element 11 |
| 19 | 2346.3639 | d19 | air |  |
| 20 | infinity | 1.2231 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.6795 | air |  |
| 22 | infinity | 0.5096 | 1.51633 / 64.14 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 3.7982E-04 | -4.3853E-07 | 5.6902E-09 |
| 3 | 0 | -1.3553E-04 | -3.6036E-07 | 2.4619E-09 |
| 8 | 0 | -2.3232E-06 | 7.9862E-08 | 2.5004E-08 |
| 17 | 0 | -8.274E-05 | -2.7423E-05 | 9.8465E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.02489 | mm | 0.0201 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 8.70228 | mm | 0.0348 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 14.5911 | mm | 0.0584 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
