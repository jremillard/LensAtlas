# Super wide angle camera lens, 7 elements, f/1.3

- lens: US5861999A/embodiment-3
- source: US5861999A
- example: Embodiment 3 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.3
- half_field_deg: 58.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Seimitsu Kabushiki Kaisha from the patent "Super wide angel lens system using
an aspherical lens". It has 7 elements and 2 aspheric surfaces. The focal length is 1 mm at f/1.3,
with a half field of 58.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- All lengths are given for a focal length of 1.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.66 | 0.364 | 1.7725 / 49.6 | element 1 |
| 2 | 3.274 | 1.637 | air |  |
| 3 | -8.06 | 2.485 | 1.49176 / 57.4 | element 2, asphere |
| 4 | 3.032 | 3.046 | air | asphere |
| 5 | -11.339 | 0.655 | 1.84666 / 23.8 | element 3 |
| 6 | -3.881 | 0.546 | air |  |
| 7 | infinity | 2.417 | air | stop |
| 8 | 28.148 | 0.327 | 1.84666 / 23.8 | element 4 |
| 9 | 3.022 | 1.455 | 1.51633 / 64.1 | element 5 |
| 10 | -4.79 | 0.036 | air |  |
| 11 | 4 | 0.327 | 1.84666 / 23.8 | element 6 |
| 12 | 2.425 | 1.637 | 1.7725 / 49.6 | element 7 |
| 13 | -11.318 | 0 | air |  |
| 14 | infinity | 0.437 | 1.51633 / 64.1 | plate |
| 15 | infinity | 2.501 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.0485E-02 | -2.5925E-03 | 2.4634E-04 | -1.1119E-05 |
| 4 | 0 | 5.0708E-02 | -5.2255E-03 | 3.4087E-03 | -7.3846E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 3 in text.md |
| bf | paraxial focus from the last surface |  | 2.501 | mm | 0.006 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: under table 5 the aspheric terms of surface 3 are those of embodiment 2 once
  more. The right ones are used here: A4, A6 and A8 from table 9 (conditions 2 to 4: 2.0485E-02,
  -2.5925E-03, 2.4634E-04), and A10 = -1.1119E-05 calculated from the heights in table 6, which
  follow within 0.000002.
- The terms of surface 4 are printed the same as in embodiment 2 too. No other table confirms them,
  but real rays stay sharp up to 58 degrees with them.
- The table was read by an AI from the text of the patent and traced before it was taken.
