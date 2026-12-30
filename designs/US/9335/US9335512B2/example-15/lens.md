# Miniature camera lens, 5 elements, 4.22 mm

- lens: US9335512B2/example-15
- source: US9335512B2
- example: Example 15, TABLE-US-00029 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.22
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Image capturing lens and image
capturing apparatus provided with the image capturing lens". It has 5 elements and 10 aspheric
surfaces. The focal length is 4.22 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1509 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5517 | 0.748 | 1.544884 / 54.87 | element 1, asphere |
| 2 | 12.1695 | 0.0747 | air | asphere |
| 3 | 67.8350 | 0.3603 | 1.613986 / 25.48 | element 2, asphere |
| 4 | 5.3910 | 0.4778 | air | asphere |
| 5 | -10.0271 | 0.4788 | 1.544884 / 54.87 | element 3, asphere |
| 6 | -6.6952 | 0.4419 | air | asphere |
| 7 | -3.5241 | 0.4114 | 1.633506 / 23.63 | element 4, asphere |
| 8 | -4.3631 | 0.0816 | air | asphere |
| 9 | 1.5001 | 0.5413 | 1.544884 / 54.87 | element 5, asphere |
| 10 | 1.0720 | 0.5665 | air | asphere |
| 11 | infinity | 0.145 | 1.516330 / 64.14 | filter or cover glass |
| 12 | infinity | 0.4258 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -17.61968 | -1.001091E-02 | 6.414825E-01 | -4.834842E-01 | 9.451157E-01 | -9.295454E+00 | 2.871818E+01 | -4.357278E+01 | 3.620708E+01 | -1.577544E+01 | 2.785068E+00 |
| 2 | -99 | -7.057023E-03 | -2.344211E-01 | 1.296151E+00 | -7.420864E+00 | 2.406558E+01 | -4.871171E+01 | 6.355979E+01 | -5.157143E+01 | 2.344193E+01 | -4.535298E+00 |
| 3 | 19.30001 | -1.656705E-02 | -2.472372E-01 | 1.12419E+00 | -6.124648E+00 | 2.088744E+01 | -4.584212E+01 | 6.628776E+01 | -5.970829E+01 | 2.987684E+01 | -6.280523E+00 |
| 4 | -1.09804464 | 6.965972E-02 | -5.137852E-01 | 2.081585E+00 | -6.557301E+00 | 1.706139E+01 | -3.461227E+01 | 5.074081E+01 | -4.777118E+01 | 2.510409E+01 | -5.501663E+00 |
| 5 | 9e-06 | 1.833697E-01 | -4.485171E-01 | -1.851231E+00 | 9.637982E+00 | -1.353605E+01 | -1.252227E+01 | 6.439297E+01 | -8.549396E+01 | 5.177907E+01 | -1.226156E+01 |
| 6 | -0.9998739175 | 1.072057E-01 | 1.090396E+00 | -1.23807E+01 | 5.308647E+01 | -1.286913E+02 | 1.923636E+02 | -1.8144E+02 | 1.054949E+02 | -3.460109E+01 | 4.913246E+00 |
| 7 | -89.30001 | -2.724368E-02 | 8.478033E-01 | -3.575196E+00 | 1.136761E+01 | -2.419028E+01 | 3.348459E+01 | -3.058899E+01 | 1.792322E+01 | -6.108252E+00 | 9.177311E-01 |
| 8 | -13.32932 | 1.013356E-01 | -3.698592E-01 | 1.889138E+00 | -4.740764E+00 | 8.562247E+00 | -1.12581E+01 | 9.672872E+00 | -5.036014E+00 | 1.438046E+00 | -1.725862E-01 |
| 9 | -51.04966 | 4.72068E-01 | -7.850973E-01 | 5.602258E-01 | -1.546355E+00 | 3.449E+00 | -3.952901E+00 | 2.545047E+00 | -9.33359E-01 | 1.815323E-01 | -1.448102E-02 |
| 10 | -4.000009 | 1.141694E-01 | -1.041113E+00 | 2.728863E+00 | -4.805668E+00 | 5.594656E+00 | -4.278359E+00 | 2.124665E+00 | -6.580447E-01 | 1.150239E-01 | -8.628135E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.4258 | mm | 0.005 | printed | TABLE-US-00029 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
- The patent does not print the focal length of this example: 4.22 mm is calculated from the table.
  The printed distance of the image plane, 0.4258 mm, is compared instead.
