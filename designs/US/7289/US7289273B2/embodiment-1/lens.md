# Zoom lens, 4 elements, 3.12693 to 8.05103 mm, f/2.8201 to 4.8293

- lens: US7289273B2/embodiment-1
- source: US7289273B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.12693 to 8.05103
- f_number: 2.8201 to 4.8293
- half_field_deg: 37.7 to 15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus
having the same". It has 4 elements and 6 aspheric surfaces. The focal length is 3.12693 to 8.05103
mm at f/2.8201 to 4.8293, with a half field of 37.7 to 15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d11 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 3.12693 | 2.8201 | 37.7 | 4.57449 | 0.70324 | 0.30205 | 0.000127 |
| 2 | 4.81086 | 3.5039 | 25 | 2.39301 | 2.0023 | 0.31424 | -0.006317 |
| 3 | 8.05103 | 4.8293 | 15 | 0.77046 | 4.51175 | 0.30157 | 0.006138 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.1212 | 0.8057 | 1.52542 / 55.78 | element 1, asphere |
| 2 | 3.8887 | d2 | air | asphere |
| 3 | infinity | 0.6307 | air | stop |
| 4 | 2.463 | 1.3771 | 1.52542 / 55.78 | element 2, asphere |
| 5 | -3.3002 | 0.9651 | air | asphere |
| 6 | -7.7807 | 1.2085 | 1.60687 / 27.03 | element 3 |
| 7 | 3.2153 | d7 | air | asphere |
| 8 | 232.0586 | 1.199 | 1.52542 / 55.78 | element 4 |
| 9 | -3.1595 | 0.8 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | d11 | air |  |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -2.0716E-02 | 3.5101E-03 | -2.0021E-04 |
| 2 | 0 | -2.882E-02 | 7.0639E-03 | -4.9068E-04 |
| 4 | -3.7238 | 2.01E-02 | -9.0986E-04 | 0 |
| 5 | 0 | 1.2516E-02 | 2.7283E-03 | -4.5918E-04 |
| 7 | 3.32 | -4.4575E-03 | -4.7766E-03 | 4.8172E-05 |
| 9 | -1.8885 | 1.6837E-02 | -4.0368E-03 | 2.7254E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.12693 | mm | 0.0125 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 4.81086 | mm | 0.0192 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 8.05103 | mm | 0.0322 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
