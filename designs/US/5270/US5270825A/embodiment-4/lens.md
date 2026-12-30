# Telephoto lens, 12 elements, 1 mm, f/2.1

- lens: US5270825A/embodiment-4
- source: US5270825A
- example: Embodiment 4, in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.1
- half_field_deg: 6.5
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Olympus Optical Co., Ltd. from the patent "Imaging optical system having a moire
elimination effect". It has 12 elements and 1 aspheric surface. The focal length is 1 mm at f/2.1,
with a half field of 6.5 degrees.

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
- Half field: 6.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0263 | air | stop |
| 2 | infinity | 0.0876 | 1.51633 / 64.15 |  |
| 3 | infinity | 0.1927 | air |  |
| 4 | infinity | 0.0876 | 1.51633 / 64.15 |  |
| 5 | infinity | 0.0964 | air |  |
| 6 | 0.6745 | 0.1734 | 1.78590 / 44.18 | element 1, asphere |
| 7 | 5.9213 | 0.0436 | air |  |
| 8 | -1.123 | 0.0701 | 1.78472 / 25.71 | element 2 |
| 9 | 0.6375 | 0.0816 | air |  |
| 10 | 3.41 | 0.1165 | 1.88300 / 40.78 | element 3 |
| 11 | -1.1935 | 0.0392 | air |  |
| 12 | 3.1698 | 0.0788 | 1.69680 / 55.52 | element 4 |
| 13 | -1.4952 | 0.2134 | air |  |
| 14 | infinity | 0.0964 | 1.52000 / 74.00 |  |
| 15 | infinity | 0.0175 | air |  |
| 16 | infinity | 0.1209 | 1.54869 / 45.55 |  |
| 17 | infinity | 0.1577 | 1.54869 / 45.55 |  |
| 18 | infinity | 0.1323 | 1.54869 / 45.55 |  |
| 19 | infinity | 0.0175 | air |  |
| 20 | infinity | 0.3153 | 1.80610 / 40.95 |  |
| 21 | infinity | 0.035 | 1.51633 / 64.15 |  |
| 22 | infinity | 0.022621 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 |
|---|---|---|---|---|
| 6 | 0 | 7.6013E-02 | 3.5469E-01 | 6.3098E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The printed conical coefficient P is 1 + K, so K is 0. The terms B, E, F are those of r², r⁴, r⁶.
  With the term of r² the table gives the printed focal length of 1.
