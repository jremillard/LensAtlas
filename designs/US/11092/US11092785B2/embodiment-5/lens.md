# Miniature camera lens, 5 elements, 3.63 mm, f/2.1

- lens: US11092785B2/embodiment-5
- source: US11092785B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.63
- f_number: 2.1
- half_field_deg: 41.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly
comprising five lenses of +−−+−, +−0+−, +−++−, +−+−−, or +−−−− refractive powers, image capturing
unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.63 mm
at f/2.1, with a half field of 41.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.305 | air | stop |
| 2 | 1.311 | 0.585 | 1.545 / 56.1 | element 1, asphere |
| 3 | 5.908 | 0.079 | air | asphere |
| 4 | 70.876 | 0.23 | 1.669 / 19.5 | element 2, asphere |
| 5 | 5.033 | 0.159 | air | asphere |
| 6 | infinity | 0.152 | air |  |
| 7 | -17.787 | 0.366 | 1.566 / 37.4 | element 3, asphere |
| 8 | -10.327 | 0.454 | air | asphere |
| 9 | 3.551 | 0.349 | 1.566 / 37.4 | element 4, asphere |
| 10 | 4.819 | 0.284 | air | asphere |
| 11 | 2.921 | 0.672 | 1.534 / 55.9 | element 5, asphere |
| 12 | 1.427 | 0.4 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.14248 | -2.4358E-02 | 5.5473E-02 | -2.6949E-01 | 5.81E-01 | -9.5771E-01 | 8.5876E-01 | -3.7769E-01 |
| 3 | 0.88224 | -1.4208E-01 | -1.2432E-01 | 1.3492E+00 | -4.274E+00 | 6.984E+00 | -5.9932E+00 | 2.0643E+00 |
| 4 | -81.242 | -1.3433E-01 | 1.8094E-01 | 1.3492E+00 | -5.472E+00 | 1.0109E+01 | -9.3181E+00 | 3.4171E+00 |
| 5 | -14.52 | -7.8559E-03 | 3.8264E-01 | -1.9596E-01 | 4.4371E-01 | -1.7608E+00 | 3.2825E+00 | -1.8451E+00 |
| 7 | 96.644 | -2.5553E-01 | 1.612E-01 | -1.1151E+00 | 4.8619E+00 | -1.1621E+01 | 1.3596E+01 | -5.9068E+00 |
| 8 | 21.16 | -1.7396E-01 | -6.0233E-01 | 3.2745E+00 | -1.0019E+01 | 1.8713E+01 | -2.1358E+01 | 1.4216E+01 |
| 9 | -18.476 | 1.7111E-02 | -3.0874E-01 | 6.8225E-01 | -1.117E+00 | 1.0945E+00 | -7.092E-01 | 3.0492E-01 |
| 10 | -99 | -4.9785E-02 | -6.8494E-02 | 2.6411E-01 | -4.2627E-01 | 3.3478E-01 | -1.4277E-01 | 3.4124E-02 |
| 11 | -1.9783 | -4.9116E-01 | 2.8466E-01 | -7.5809E-02 | 1.0196E-02 | -8.6238E-04 | 1.763E-04 | -4.1749E-05 |
| 12 | -1 | -3.7752E-01 | 2.6761E-01 | -1.5243E-01 | 6.0005E-02 | -1.5272E-02 | 2.3902E-03 | -2.146E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -4.7717E+00 | 5.4665E-01 |
| 9 | -7.5719E-02 | 7.9374E-03 |
| 10 | -4.3141E-03 | 2.2501E-04 |
| 11 | 4.565E-06 | -1.8224E-07 |
| 12 | 9.5999E-06 | -1.4451E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.63 | mm | 0.0145 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.96 | mm | 0.0237 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.11 | mm | 0.0649 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 42.74 | mm | 0.342 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 21.69 | mm | 0.174 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.2 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
