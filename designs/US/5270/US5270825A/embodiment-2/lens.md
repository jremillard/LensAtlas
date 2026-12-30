# Telephoto lens, 5 elements, 1 mm, f/14.2

- lens: US5270825A/embodiment-2
- source: US5270825A
- example: Embodiment 2, in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 14.2
- half_field_deg: 3.96
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Olympus Optical Co., Ltd. from the patent "Imaging optical system having a moire
elimination effect". It has 5 elements and 1 aspheric surface. The focal length is 1 mm at f/14.2,
with a half field of 3.96 degrees.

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
- Half field: 3.96 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0072 | air | stop |
| 2 | infinity | 0.0362 | 1.51633 / 64.15 |  |
| 3 | infinity | 0.1183 | air |  |
| 4 | 0.2077 | 0.0821 | 1.71300 / 53.84 | element 1, asphere |
| 5 | -2.3524 | 0.0644 | air |  |
| 6 | -0.3082 | 0.0532 | 1.75520 / 27.51 | element 2 |
| 7 | 0.1928 | 0.1193 | air |  |
| 8 | 0.7072 | 0.0687 | 1.59270 / 35.29 | element 3 |
| 9 | -0.4648 | 0.1132 | air |  |
| 10 | infinity | 0.0362 | 1.51633 / 64.15 |  |
| 11 | infinity | 0.440079 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 |
|---|---|---|---|---|
| 4 | 0 | -1.4089E-01 | 5.5469E+00 | -3.7135E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The printed conical coefficient P is 1 + K, so K is 0. The terms B, E, F are those of r², r⁴, r⁶.
  With the term of r² the table gives the printed focal length of 1.
