# Zoom lens for video cameras, 13 elements, 1 to 7.82 mm, f/2.85 to 2.84

- lens: US6414800B1/example-8
- source: US6414800B1
- example: Numerical example 8, in text.md
- type: zoom lens for video cameras
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.82
- f_number: 2.85 to 2.84
- half_field_deg: 29.95 to 4.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for video cameras by Canon Kabushiki Kaisha from the patent "Variable magnification
optical system and camera having the same". It has 13 elements and 1 aspheric surface. The focal
length is 1 to 7.82 mm at f/2.85 to 2.84, with a half field of 29.95 to 4.2 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.85 | 29.95 | 0.14 | 3.19 | 1.44 | 0.8364093 |
| 2 | 4.16 | not given | not given | 2.41 | 0.92 | 0.74 | 1.546373 |
| 3 | 7.82 | 2.84 | 4.2 | 3.05 | 0.28 | 1.11 | 1.178348 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.191 | 0.24 | 1.84666 / 23.8 | element 1 |
| 2 | 4.108 | 1.09 | 1.48749 / 70.2 | element 2 |
| 3 | -29.65 | 0.03 | air |  |
| 4 | 3.612 | 0.62 | 1.696797 / 55.5 | element 3 |
| 5 | 11.629 | d5 | air |  |
| 6 | 11.021 | 0.14 | 1.804 / 46.6 | element 4 |
| 7 | 0.994 | 0.54 | air |  |
| 8 | -3.274 | 0.11 | 1.719995 / 50.2 | element 5 |
| 9 | 5.236 | 0.09 | air |  |
| 10 | 2.063 | 0.37 | 1.84666 / 23.8 | element 6 |
| 11 | -10.253 | 0.1 | 1.772499 / 49.6 | element 7 |
| 12 | 4.257 | d12 | air |  |
| 13 | infinity | 0.26 | air | stop |
| 14 | 2.296 | 0.34 | 1.583126 / 59.4 | element 8, asphere |
| 15 | 10.31 | 0.17 | air |  |
| 16 | 8.535 | 0.12 | 1.761821 / 26.5 | element 9 |
| 17 | 2.545 | 0.04 | air |  |
| 18 | 3.479 | 0.31 | 1.518229 / 58.9 | element 10 |
| 19 | -3.479 | 0.29 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | -9.188 | 0.28 | 1.603112 / 60.6 | element 11 |
| 22 | -3.192 | 0.03 | air |  |
| 23 | 2.764 | 0.5 | 1.48749 / 70.2 | element 12 |
| 24 | -2.764 | 0.1 | 1.84666 / 23.8 | element 13 |
| 25 | -9.694 | 0.81 | air |  |
| 26 | infinity | 0.59 | 1.51633 / 64.1 | glass block |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -5.44933 | 3.579149E-02 | 7.73545E-03 | -7.91037E-02 | 9.89082E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.0085 | printed | Numerical example 8, in text.md |
| f_2 | focal length | position 2 | 4.16 | mm | 0.0085 | printed | Numerical example 8, in text.md |
| f_3 | focal length | position 3 | 7.82 | mm | 0.0085 | printed | Numerical example 8, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales the lens to a focal length of 1 at the wide end. The lengths are relative, not
  mm.
- **Misprint corrected:** radius of surface 10 from 2.863 to 2.063. As printed, the focal length at
  the wide end is 13 % too short and the image does not stay in one place.
- The table was read by an AI from the text of the patent and traced before it was taken.
