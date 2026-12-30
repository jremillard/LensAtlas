# Wide-angle lens for a phone, 6 elements, 1.46 mm, f/2.38

- lens: US10302917B2/table-3
- source: US10302917B2
- example: Table 3, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.46
- f_number: 2.38
- half_field_deg: 72.245
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for a phone by Ace Solutech from the patent "Super wide-angle lens and imaging
device including the same". It has 6 elements with 12 aspheric surfaces. The focal length is 1.46 mm
at f/2.38, with a half field of 72.245 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 72.245 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.54302 | 0.2 | 1.5441 / 56.09278 | asphere |
| 2 | 0.59356 | 0.6601 | air | asphere |
| 3 | 1.3879 | 0.40001 | 1.5441 / 56.09278 | asphere |
| 4 | -126.87409 | 0.06516 | air | asphere |
| 5 | infinity | 0.07981 | air | stop |
| 6 | 8.74369 | 0.47406 | 1.5441 / 56.09278 | asphere |
| 7 | -1.23214 | 0.03 | air | asphere |
| 8 | 24.29459 | 0.2 | 1.65041 / 21.47439 | asphere |
| 9 | 1.82952 | 0.2454 | air | asphere |
| 10 | -7.42444 | 0.63984 | 1.5441 / 56.09278 | asphere |
| 11 | -0.77156 | 0.03 | air | asphere |
| 12 | 1.07683 | 0.24 | 1.63916 / 23.51650 | asphere |
| 13 | 0.61217 | 0.5 | air | asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.19733 | plane plate |
| 15 | infinity | 0.59592 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.7841E-01 | -8.3009E-01 | 6.5483E-01 | -2.6987E-01 | 4.343E-02 | 0 |
| 2 | -0.3497 | 5.8418E-01 | 4.6744E-01 | -7.89904E+00 | 2.235092E+01 | -3.490484E+01 | 2.646525E+01 |
| 3 | 0.53507 | 8.155E-02 | 5.494E-02 | -1.1027E-01 | 2.96055E+00 | -2.90389E+00 | 2.25426E+00 |
| 4 | 0 | -1.0382E-01 | -3.7884E-01 | 1.62342E+00 | 4.37274E+00 | -4.453743E+01 | 7.352403E+01 |
| 6 | 38.27983 | -1.9192E-01 | -2.86927E+00 | 2.859727E+01 | -2.4301383E+02 | 9.6875271E+02 | -1.7072486E+03 |
| 7 | 2.7137 | -5.3851E-01 | 3.90381E+00 | -1.934227E+01 | 4.029529E+01 | -3.558902E+01 | 3.40389E+00 |
| 8 | 0 | -1.08415E+00 | 3.40658E+00 | -1.204401E+01 | 1.718882E+01 | -1.000595E+01 | 0 |
| 9 | 0.49359 | -6.3026E-01 | 1.31102E+00 | -2.6144E+00 | 3.33185E+00 | -2.44353E+00 | 7.8394E-01 |
| 10 | 0 | -6.584E-02 | 4.9803E-01 | -1.39824E+00 | 1.8269E+00 | -1.20479E+00 | 3.1858E-01 |
| 11 | -0.82325 | 3.7766E-01 | -1.0231E-01 | 1.8354E-01 | -4.6038E-01 | 3.7055E-01 | -9.554E-02 |
| 12 | -13.31294 | -8.82E-02 | 2.147E-02 | -2.49E-03 | 2.4E-04 | 0 | 0 |
| 13 | -4.64147 | -1.3826E-01 | 7.725E-02 | -3.79E-02 | 1.237E-02 | -2.35E-03 | 1.9E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.46 | mm | 0.00584 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
