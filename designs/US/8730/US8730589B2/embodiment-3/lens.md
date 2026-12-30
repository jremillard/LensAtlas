# Phone camera lens, 4 plastic elements, 2.81 mm, f/2.4

- lens: US8730589B2/embodiment-3
- source: US8730589B2
- example: Embodiment 3, in text.md
- type: camera lens, prime
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.81
- f_number: 2.4
- half_field_deg: 32.995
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
- Half field: 32.995 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.03 | air | stop |
| 2 | 1.74 | 0.63 | 1.54 / 56.1 | element 1, asphere |
| 3 | -2.94 | 0.03 | air | asphere |
| 4 | 9.89 | 0.32 | 1.64 / 23.9 | element 2, asphere |
| 5 | 1.89 | 0.49 | air | asphere |
| 6 | -1.74 | 0.6 | 1.53 / 56.0 | element 3, asphere |
| 7 | -0.71 | 0.05 | air | asphere |
| 8 | 3.5 | 0.52 | 1.53 / 56.0 | element 4, asphere |
| 9 | 0.74 | 0.39 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 58.6 | filter |
| 11 | infinity | 0.47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.0679 | -1.085E-01 | 3.749E-01 | -2.4247E+00 | 4.982E+00 | -2.8771E+00 | -2.2221E+00 |
| 3 | 2.4942 | -3.58E-01 | 6.052E-01 | -3.525E-01 | 1.369E-01 | -3.413E-01 | -4.302E-01 |
| 4 | -363.1415 | -3.299E-01 | 4.364E-01 | 6.292E-01 | -9.918E-01 | -4.7E-02 | 1.79E-01 |
| 5 | -1.0947 | -4.66E-02 | -1.61E-02 | -1.59E-02 | 9.928E-01 | -1.6038E+00 | 7.767E-01 |
| 6 | -28.1603 | -3.391E-01 | 3.36E-01 | -1.645E-01 | -1.091E-01 | 4.091E-01 | -2.294E-01 |
| 7 | -3.5387 | -3.023E-01 | 2.264E-01 | -1.354E-01 | 9.79E-02 | 1.311E-01 | -9.52E-02 |
| 8 | 0.3002 | -3.881E-01 | 2.783E-01 | -8.51E-02 | -5.3E-03 | 5.2E-03 | 1E-04 |
| 9 | -5.8045 | -2.043E-01 | 1.462E-01 | -8.73E-02 | 3.28E-02 | -7.3E-03 | 6.9E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.81 | mm | 0.055 | printed | table 12 |
| bf | paraxial image distance from the last surface |  | 0.47 | mm | 0.03 | printed | table 9 |
| f_L1 | focal length of surfaces 2 to 3 alone |  | 2.103 | mm | 0.042 | printed | the text behind table 12 |
| f_L2 | focal length of surfaces 4 to 5 alone |  | -3.694 | mm | 0.074 | printed | the text behind table 12 |
| f_L3 | focal length of surfaces 6 to 7 alone |  | 1.86 | mm | 0.037 | printed | the text behind table 12 |
| f_L4 | focal length of surfaces 8 to 9 alone |  | -1.874 | mm | 0.037 | printed | the text behind table 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Embodiment 4 of the patent is the same lens with the stop 0.002 mm in front of surface 1 and terms
  that differ in the third digit.
- The patent prints the indices with two decimals only (1.54, 1.53, 1.64). With 1.5445, 1.5345 and
  1.642, which are usual for such plastics, all printed focal lengths follow within 0.5 %, the whole
  lens within 2.3 %.
- The focal length of the table is 2.852 mm, the patent prints 2.81 mm: the indices are printed with
  two decimals only.
- The table was read by an AI from the text of the patent and traced before it was taken.
