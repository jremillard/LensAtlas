# Wide-angle lens, 6 elements, 1.701 mm, f/2

- lens: US12650579B2/embodiment-1
- source: US12650579B2
- example: Embodiment 1, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.701
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Immervision from a patent on ultra-wide-angle miniature lenses. It has 6
elements and 12 aspheric surfaces. The focal length is 1.701 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.904 | 0.32 | 1.516 / 57.038 | element 1, asphere |
| 2 | 1.185 | 0.545 | air | asphere |
| 3 | infinity | 0.116 | air |  |
| 4 | 2.541 | 0.675 | 1.545 / 55.987 | element 2, asphere |
| 5 | -1.676 | 0.209 | air | asphere |
| 6 | 3.446 | 0.275 | 1.661 / 20.382 | element 3, asphere |
| 7 | 1.606 | 0.086 | air | asphere |
| 8 | 2.895 | 0.734 | 1.535 / 55.584 | element 4, asphere |
| 9 | 4.286 | 0.095 | air | asphere |
| 10 | 2.082 | 0.592 | 1.516 / 57.038 | element 5, asphere |
| 11 | -1.177 | 0.123 | air | asphere |
| 12 | 1.356 | 0.307 | 1.64 / 23.503 | element 6, asphere |
| 13 | 0.653 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | filter |
| 15 | infinity | 0.549 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 99.99 | 2.316E-01 | -3.076E-01 | 1.997E-01 | 1.505E-01 | -5.238E-01 | 5.79E-01 | -3.389E-01 | 1.049E-01 | -1.356E-02 |
| 2 | -3.501 | 6.836E-01 | 3.999E-02 | -3.21E+00 | 2.121E+01 | -6.943E+01 | 1.467E+02 | -1.833E+02 | 9.537E+01 | 3.166E+01 |
| 4 | -25.138 | 2.122E-01 | -1.014E+00 | 7.475E+00 | -4.373E+01 | 1.65E+02 | -3.851E+02 | 5.219E+02 | -3.549E+02 | 7.957E+01 |
| 5 | 1.778 | -2.333E-01 | 4.925E-01 | -2.95E-01 | -3.702E+00 | 1.785E+01 | -3.956E+01 | 4.818E+01 | -3.092E+01 | 8.222E+00 |
| 6 | -47.929 | -4.449E-01 | 6.21E-01 | -1.722E+00 | 4.353E+00 | -8.369E+00 | 1.096E+01 | -9.357E+00 | 4.774E+00 | -1.051E+00 |
| 7 | -11.388 | -1.536E-01 | 2.669E-01 | -4.875E-01 | 6.783E-01 | -6.397E-01 | 4.179E-01 | -1.777E-01 | 3.393E-02 | 2.65E-03 |
| 8 | -1.173 | -1.433E-01 | 2.676E-01 | -2.726E-01 | -2.203E-01 | 9.346E-01 | -1.125E+00 | 7.094E-01 | -2.404E-01 | 3.533E-02 |
| 9 | 4.592 | -4.201E-01 | 3.634E-02 | 2.328E-02 | 3.809E-01 | -9.132E-01 | 1.017E+00 | -6.363E-01 | 2.166E-01 | -3.091E-02 |
| 10 | -13.3 | 2.915E-02 | -2.383E-01 | 3.208E-01 | -3.004E-01 | 1.883E-01 | -6.677E-02 | 1.22E-02 | -1.489E-03 | 1.519E-04 |
| 11 | -2.519 | 3.03E-01 | -2.159E-01 | 5.303E-02 | -3.198E-03 | 1.193E-02 | -7.249E-03 | 8.246E-04 | -6.014E-04 | 3.196E-04 |
| 12 | -9.802 | -1.522E-01 | -3.389E-01 | 4.659E-01 | -3.406E-01 | 1.735E-01 | -5.838E-02 | 9.526E-03 | -1.027E-03 | 4.241E-04 |
| 13 | -3.002 | -2.822E-01 | 1.68E-01 | -6.323E-02 | 1.51E-02 | -2.597E-03 | 3.694E-04 | -3.599E-05 | -5.848E-07 | 5.073E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.701 | mm | 0.0088 | printed | lens table of Embodiment 1 in text.md |
| f_e1 | focal length of element 1 |  | -2.171 | mm | 0.022 | printed | table 12 |
| f_e2 | focal length of element 2 |  | 1.96 | mm | 0.02 | printed | table 12 |
| f_e3 | focal length of element 3 |  | -4.797 | mm | 0.048 | printed | table 12 |
| f_e4 | focal length of element 4 |  | 14.03 | mm | 0.14 | printed | table 12 |
| f_e5 | focal length of element 5 |  | 1.548 | mm | 0.015 | printed | table 12 |
| f_e6 | focal length of element 6 |  | -2.362 | mm | 0.024 | printed | table 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives no field angle for the single embodiments.
- The table was read by an AI from the text of the patent and traced before it was taken.
