# Phone lens, 6 elements, 2.061 mm, f/2.4

- lens: US9927597B2/embodiment-2
- source: US9927597B2
- example: Embodiment 2, in text.md
- type: phone camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.061
- f_number: 2.4
- half_field_deg: 64.48
- wavelength_um: 0.5876
- reading: AI

## Description

A phone lens by Kolen from the patent "Photographic lens and photographic apparatus including the
same". It has 6 elements with 12 aspheric surfaces. The focal length is 2.061 mm at f/2.4.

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
- Half field: 64.48 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.8902 | 0.35 | 1.547 / 56.071 | asphere |
| 2 | -3.2311 | 0.1065 | air | asphere |
| 3 | 3.6296 | 0.3 | 1.547 / 56.071 | asphere |
| 4 | 11.7903 | 0.1521 | air | asphere |
| 5 | infinity | 0.0474 | air | stop |
| 6 | 5.2431 | 0.4551 | 1.547 / 56.071 | asphere |
| 7 | -1.425 | 0.1157 | air | asphere |
| 8 | -5.0445 | 0.2 | 1.658 / 21.521 | asphere |
| 9 | 3.1008 | 0.2026 | air | asphere |
| 10 | -3.534 | 0.7306 | 1.547 / 56.071 | asphere |
| 11 | -0.6906 | 0.04 | air | asphere |
| 12 | 1.1653 | 0.35 | 1.538 / 55.801 | asphere |
| 13 | 0.4909 | 0.5 | air | asphere |
| 14 | infinity | 0.11 | air |  |
| 15 | infinity | 0.64 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -12.8272 | 7.42E-02 | -6.43E-02 | 3.45E-02 | -1.06E-02 |
| 2 | -84.1796 | 9.74E-02 | -1.284E-01 | 1.26E-02 | 1.046E-01 |
| 3 | -9.0801 | -1.158E-01 | -6.669E-01 | 9.187E-01 | -2.433E-01 |
| 4 | -179.0765 | -2.835E-01 | -4.3E-03 | -6.189E-01 | 3.4027E+00 |
| 6 | 69.1942 | -2.313E-01 | -5.747E-01 | 5.24E-02 | -3.1112E+00 |
| 7 | -10.1624 | -5.547E-01 | -4.204E-01 | 1.1669E+00 | -1.608E+00 |
| 8 | 36.2071 | -3.239E-01 | -1.3277E+00 | 3.5441E+00 | -1.6502E+00 |
| 9 | 4.7388 | -2.442E-01 | -3.51E-01 | 1.1065E+00 | -1.3174E+00 |
| 10 | -4.5079 | 1.278E-01 | -7.44E-02 | -7.66E-02 | 6.6E-02 |
| 11 | -0.7919 | 4.61E-01 | -4.836E-01 | 4.223E-01 | -6.14E-02 |
| 12 | -15.5311 | -1.663E-01 | 4.34E-02 | 5.6E-03 | -1.7E-03 |
| 13 | -3.83 | -1.77E-01 | 1.048E-01 | -4.58E-02 | 1.1E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.061 | mm | 0.00824 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of conditions at the end of the patent prints the full field, 128.96 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
