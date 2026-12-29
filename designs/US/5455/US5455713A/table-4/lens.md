# Projection lens for a television tube, 121.4 mm, F/1.2

- lens: US5455713A/table-4
- source: US5455713A
- example: Table 4, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- half_field_deg: see the table
- magnification: see the table
- wavelength_um: 0.54607
- reading: AI

## Description

A lens for projection television, by U.S. Precision Lens, from the patent "High performance,
thermally-stabilized projection television lens systems". It throws the picture of a bright
one-color tube on a large screen. A weak front lens with aspheres corrects the errors of the wide
beam, the lenses in the middle do the work, and a strong negative lens stands at the tube. Most of
the power is in glass, so warmth hardly moves the focus. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | magnification | F-number | half field (deg) | d12 | object distance |
|---|---|---|---|---|---|---|
| 1 | 121.439 | -0.09 | 1.19 | 32 | 64.518 | 1484.644 |
| 2 | 120.815 | -0.0988 | 1.19 | 32 | 65.355 | 1357.711 |
| 3 | 120.122 | -0.109 | 1.19 | 32 | 66.296 | 1236.432 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -169.1728 | 10 | 1.49354 / 57.3 | asphere |
| 2 | -501.3997 | 26.21444 | air | asphere |
| 3 | 207.2121 | 30.3 | 1.64129 / 55.2 |  |
| 4 | -138.6491 | 16.65592 | air |  |
| 5 | -215.4754 | 6.2 | 1.73432 / 28.1 |  |
| 6 | 129.571 | 0.082 | air |  |
| 7 | 130.2845 | 31 | 1.64129 / 55.2 |  |
| 8 | -130.2845 | 0.15 | air |  |
| 9 | 95.3243 | 16 | 1.49354 / 57.3 | asphere |
| 10 | 162.6043 | 10.61249 | air |  |
| 11 | -1703.271 | 15.25198 | 1.49354 / 57.3 | asphere |
| 12 | 994.931 | d12 | air | asphere |
| 13 | -72.6908 | 5 | 1.53111 / 46.5 | asphere |
| 14 | -72 | 6 | 1.43900 / 50.0 | cooling liquid |
| 15 | infinity | 11 | 1.53700 / 50.0 | glass of the tube |
| 16 | infinity | 0.00407 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.7556E-07 | -4.7815E-12 | -1.5952E-14 | 4.8239E-19 | 3.3058E-22 | -2.8535E-26 |
| 2 | 0 | 8.2442E-07 | 6.8237E-11 | -2.3892E-14 | 4.6961E-19 | 1.0456E-21 | -1.5233E-25 |
| 9 | 0 | 3.9144E-08 | 2.6405E-12 | 5.29E-15 | 1.2735E-18 | 9.4991E-23 | -7.6842E-26 |
| 11 | 0 | 9.6684E-07 | -9.6024E-11 | 6.7041E-15 | -1.2783E-17 | 3.0837E-21 | -7.9844E-26 |
| 12 | 0 | 1.2158E-06 | 7.1548E-11 | -7.9963E-14 | 3.3385E-17 | -9.4825E-21 | 1.5438E-24 |
| 13 | 0 | -1.1783E-06 | 9.2161E-10 | -3.1954E-13 | 2.069E-17 | 1.0862E-20 | -1.8707E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 121.439 | mm | 0.242878 | printed | Table 4 |
| magnification_1 | magnification | position 1 | -0.09 |  | 0.00036 | printed | Table 4 |
| f_2 | focal length | position 2 | 120.815 | mm | 0.24163 | printed | Table 4 |
| magnification_2 | magnification | position 2 | -0.0988 |  | 0.000395 | printed | Table 4 |
| f_3 | focal length | position 3 | 120.122 | mm | 0.240244 | printed | Table 4 |
| magnification_3 | magnification | position 3 | -0.109 |  | 0.000436 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. It follows from the printed magnification.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
