# Phone camera lens, 4 plastic elements, 3.04 mm, f/2.38

- lens: US8730589B2/embodiment-1
- source: US8730589B2
- example: Embodiment 1, in text.md
- type: camera lens, prime
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.04
- f_number: 2.38
- half_field_deg: 36.735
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
- Stop: 0.02 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.735 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.53 | 0.57 | 1.54 / 56.1 | element 1, asphere |
| 2 | -4.8 | 0.03 | air | asphere |
| 3 | 11.09 | 0.27 | 1.64 / 23.9 | element 2, asphere |
| 4 | 1.76 | 0.52 | air | asphere |
| 5 | -6.35 | 0.71 | 1.53 / 56 | element 3, asphere |
| 6 | -0.93 | 0.33 | air | asphere |
| 7 | -26.15 | 0.3 | 1.53 / 56.0 | element 4, asphere |
| 8 | 1.03 | 0.3 | air | asphere |
| 9 | infinity | 0.21 | 1.52 / 54.5 | filter |
| 10 | infinity | 0.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.95 | 1.3E-03 | 1.068E-01 | -4.539E-01 | 5.299E-01 | -2.224E-01 |
| 2 | 0 | 3.58E-02 | -6.45E-02 | 3.216E-01 | -6.578E-01 | 2.207E-01 |
| 3 | 0 | -1.08E-02 | -9.46E-02 | 5.746E-01 | -5.004E-01 | -8.85E-02 |
| 4 | -11.49 | 2.471E-01 | -4.233E-01 | 7.73E-01 | -4.42E-01 | -1.8E-02 |
| 5 | 30.92 | 8.88E-02 | -8.69E-02 | 3.32E-02 | 6.01E-02 | -2.59E-02 |
| 6 | -6.11 | -3.054E-01 | 6.127E-01 | -7.825E-01 | 5.434E-01 | -1.36E-01 |
| 7 | 0 | -1.53E-01 | -9E-03 | 3.74E-02 | -7.3E-03 | -5.9E-05 |
| 8 | -6.99 | -1.338E-01 | 4.36E-02 | -1.08E-02 | 1.4E-03 | -1.2E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.04 | mm | 0.096 | printed | table 4 |
| bf | paraxial image distance from the last surface |  | 0.51 | mm | 0.08 | printed | table 1 |
| f_L1 | focal length of surfaces 1 to 2 alone |  | 2.193 | mm | 0.044 | printed | the text behind table 4 |
| f_L2 | focal length of surfaces 3 to 4 alone |  | -3.308 | mm | 0.066 | printed | the text behind table 4 |
| f_L3 | focal length of surfaces 5 to 6 alone |  | 1.943 | mm | 0.039 | printed | the text behind table 4 |
| f_L4 | focal length of surfaces 7 to 8 alone |  | -1.838 | mm | 0.037 | printed | the text behind table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only (1.54, 1.53, 1.64). With 1.5445, 1.5345 and
  1.642, which are usual for such plastics, all printed focal lengths follow within 0.5 %, the whole
  lens within 2.3 %.
- The focal length of the table is 3.114 mm, the patent prints 3.04 mm: the indices are printed with
  two decimals only.
- The table was read by an AI from the text of the patent and traced before it was taken.
