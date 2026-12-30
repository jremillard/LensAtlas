# Miniature camera lens, 6 elements, 2.88 mm, f/2.55

- lens: US8643957B2/embodiment-9
- source: US8643957B2
- example: Embodiment 9, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 2.55
- half_field_deg: 44.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image system". It has
6 elements and 12 aspheric surfaces. The focal length is 2.88 mm at f/2.55, with a half field of
44.1 degrees.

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
- Half field: 44.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.072 | air | stop |
| 2 | 1.972 | 0.321 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.613 | 0.083 | air | asphere |
| 4 | 1.683 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.489 | 0.147 | air | asphere |
| 6 | 2.576 | 0.57 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.89 | 0.264 | air | asphere |
| 8 | -0.563 | 0.251 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.01 | 0.074 | air | asphere |
| 10 | 5.018 | 0.592 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.111 | 0.051 | air | asphere |
| 12 | 1.614 | 0.404 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.69 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.603 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 1.2632 | 1.003E-02 | 5.565E-02 | -2.0173E-01 | -1.3435E-01 | 2.0282E+00 | -3.6199E+00 |
| 3 | -4.3821 | -1.6068E-01 | 5.0197E-01 | -7.8514E-01 | -6.166E-01 | 6.6948E-01 | -3.4242E-01 |
| 4 | -6.5892 | -3.0915E-01 | 6.0909E-01 | -9.851E-01 | -5.44E-04 | 1.4441E-02 | -1.9141E+00 |
| 5 | -7.3546 | -1.8133E-01 | 2.9666E-01 | -4.2285E-01 | 5.5311E-02 | -2.9656E-01 | 1.2347E-01 |
| 6 | 0.67839 | -1.3561E-01 | -2.5469E-02 | 6.9927E-02 | -1.2884E-01 | -1.6712E-01 | 2.1664E-02 |
| 7 | -24.213 | -2.2254E-02 | -1.7086E-01 | 3.7067E-02 | -8.9276E-03 | -1.1985E-02 | 2.0987E-02 |
| 8 | -2.1084 | 3.7856E-01 | -8.594E-01 | 1.1553E+00 | -9.1154E-01 | 5.9648E-01 | -2.2241E-01 |
| 9 | -3.0711 | 1.5794E-01 | -2.6359E-01 | 3.3387E-01 | -2.3983E-01 | 1.3231E-01 | -3.6715E-02 |
| 10 | -12.514 | -1.7171E-01 | 1.8647E-01 | -9.15E-02 | 1.194E-02 | 6.4114E-04 | -1.4724E-04 |
| 11 | -7.2227 | -4.3556E-02 | 5.5584E-03 | 1.0479E-01 | -8.6325E-02 | 2.5952E-02 | -2.7761E-03 |
| 12 | -10.081 | -1.1032E-01 | 3.245E-02 | -5.7854E-03 | 3.9699E-04 | 1.2193E-04 | -1.8914E-05 |
| 13 | -4.5423 | -8.5894E-02 | 2.6588E-02 | -6.6392E-03 | 1.0344E-03 | -1.3833E-04 | 1.1328E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
