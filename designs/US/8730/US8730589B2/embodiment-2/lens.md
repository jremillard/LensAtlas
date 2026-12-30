# Phone camera lens, 4 plastic elements, 3.11 mm, f/2.77

- lens: US8730589B2/embodiment-2
- source: US8730589B2
- example: Embodiment 2, in text.md
- type: camera lens, prime
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.11
- f_number: 2.77
- half_field_deg: 36.385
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
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.385 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.03 | air | stop |
| 2 | 1.6 | 0.49 | 1.54 / 56.1 | element 1, asphere |
| 3 | -4.5 | 0.03 | air | asphere |
| 4 | 13.49 | 0.25 | 1.64 / 23.9 | element 2, asphere |
| 5 | 1.86 | 0.65 | air | asphere |
| 6 | -4.06 | 0.58 | 1.53 / 56.0 | element 3, asphere |
| 7 | -0.9 | 0.38 | air | asphere |
| 8 | 50.04 | 0.3 | 1.53 / 56.0 | element 4, asphere |
| 9 | 0.98 | 0.3 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 54.5 | filter |
| 11 | infinity | 0.57 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.87 | -4.2E-03 | 5.24E-02 | -3.847E-01 | 4.464E-01 | -1.836E-01 |
| 3 | 0 | 3.89E-02 | 6.85E-02 | 7.11E-02 | -1.0528E+00 | 7.94E-01 |
| 4 | 0 | 2.29E-02 | -8.99E-02 | 5.673E-01 | -5.307E-01 | -1.807E-01 |
| 5 | -11.62 | 2.208E-01 | -4.378E-01 | 8.363E-01 | -4.232E-01 | -1.155E-01 |
| 6 | 5.94 | 1.218E-01 | -1.054E-01 | 3.62E-02 | 5.06E-02 | -2.67E-02 |
| 7 | -5.36 | -2.723E-01 | 6.102E-01 | -7.755E-01 | 5.402E-01 | -1.371E-01 |
| 8 | 0 | -1.083E-01 | -1.86E-02 | 3.1E-02 | -6.6E-03 | 3E-04 |
| 9 | -6.19 | -1.143E-01 | 3.44E-02 | -8.2E-03 | 1E-03 | -7.6E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.11 | mm | 0.16 | printed | table 8 |
| bf | paraxial image distance from the last surface |  | 0.57 | mm | 0.12 | printed | table 5 |
| f_L1 | focal length of surfaces 2 to 3 alone |  | 2.218 | mm | 0.044 | printed | the text behind table 8 |
| f_L2 | focal length of surfaces 4 to 5 alone |  | -3.394 | mm | 0.068 | printed | the text behind table 8 |
| f_L3 | focal length of surfaces 6 to 7 alone |  | 2.014 | mm | 0.04 | printed | the text behind table 8 |
| f_L4 | focal length of surfaces 8 to 9 alone |  | -1.872 | mm | 0.037 | printed | the text behind table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only (1.54, 1.53, 1.64). With 1.5445, 1.5345 and
  1.642, which are usual for such plastics, all printed focal lengths follow within 0.5 %, the whole
  lens within 2.3 %.
- The focal length of the table is 3.233 mm, the patent prints 3.11 mm: the indices are printed with
  two decimals only.
- The table was read by an AI from the text of the patent and traced before it was taken.
