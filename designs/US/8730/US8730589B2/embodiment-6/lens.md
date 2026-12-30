# Phone camera lens, 4 plastic elements, 3.23 mm, f/2.39

- lens: US8730589B2/embodiment-6
- source: US8730589B2
- example: Embodiment 6, in text.md
- type: camera lens, prime
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.23
- f_number: 2.39
- half_field_deg: 35.065
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Hon Hai (Foxconn) for a phone camera with a zoom made in software. All eight surfaces are
aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.065 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.85 | 0.71 | 1.54 / 56.1 | element 1, asphere |
| 2 | -3.14 | 0.03 | air | asphere |
| 3 | 9.25 | 0.28 | 1.64 / 23.9 | element 2, asphere |
| 4 | 1.73 | 0.43 | air | asphere |
| 5 | -10.93 | 1.03 | 1.53 / 56.0 | element 3, asphere |
| 6 | -0.81 | 0.16 | air | asphere |
| 7 | -9.15 | 0.35 | 1.53 / 56.0 | element 4, asphere |
| 8 | 0.86 | 0.35 | air | asphere |
| 9 | infinity | 0.21 | 1.52 / 54.5 | filter |
| 10 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.09 | -5.55E-02 | 5.26E-02 | -4.577E-01 | 9.994E-01 | -1.2025E+00 | 5.64E-01 |
| 2 | -13.69 | -2.63E-02 | -2.01E-02 | 2.17E-02 | -1.103E-01 | 2.622E-01 | -2.614E-01 |
| 3 | 0 | -7.19E-02 | 5.28E-02 | 7E-02 | 7.87E-02 | -1.694E-01 | 1.6E-02 |
| 4 | -0.19 | -1.018E-01 | 9.4E-02 | 1.46E-02 | 6.24E-02 | -1.214E-01 | 3.71E-02 |
| 5 | -642.02 | -2.02E-02 | 2.84E-02 | 2.6E-03 | -4.7E-03 | 4.33E-02 | -3.32E-02 |
| 6 | -4.58 | -1.677E-01 | 1.467E-01 | -8.78E-02 | 3.16E-02 | 1.84E-02 | -1.06E-02 |
| 7 | 0 | -2.145E-01 | 1.4E-03 | 6.09E-02 | -1.48E-02 | -6.5E-03 | 1.5E-04 |
| 8 | -6.65 | -1.744E-01 | 9.34E-02 | -3.97E-02 | 1.1E-02 | -1.9E-03 | 1.2E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.23 | mm | 0.08 | printed | table 24 |
| bf | paraxial image distance from the last surface |  | 0.6 | mm | 0.063 | printed | table 21 |
| f_L1 | focal length of surfaces 1 to 2 alone |  | 2.242 | mm | 0.045 | printed | the text behind table 24 |
| f_L2 | focal length of surfaces 3 to 4 alone |  | -3.372 | mm | 0.067 | printed | the text behind table 24 |
| f_L3 | focal length of surfaces 5 to 6 alone |  | 1.577 | mm | 0.032 | printed | the text behind table 24 |
| f_L4 | focal length of surfaces 7 to 8 alone |  | -1.445 | mm | 0.029 | printed | the text behind table 24 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only (1.54, 1.53, 1.64). With 1.5445, 1.5345 and
  1.642, which are usual for such plastics, all printed focal lengths follow within 0.5 %, the whole
  lens within 2.3 %.
- The focal length of the table is 3.291 mm, the patent prints 3.23 mm: the indices are printed with
  two decimals only.
- The table was read by an AI from the text of the patent and traced before it was taken.
