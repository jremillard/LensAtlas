# Small camera lens, 6 elements

- lens: US12339423B2/embodiment-1
- source: US12339423B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A small camera lens by Sekonix whose first lens has no power, so that its place matters little. It
has 6 plastic elements with aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.783 | 0.29 | 1.535 / 56 | element 1, asphere |
| 2 | 2.683 | 0.2 | air | asphere |
| 3 | 1.657 | 0.5 | 1.544 / 56 | element 2, asphere |
| 4 | -2.329 | 0.1 | air | asphere |
| 5 | -1.952 | 0.14 | 1.651 / 21.5 | element 3, asphere |
| 6 | infinity | 0.17 | air | asphere |
| 7 | 6.611 | 0.23 | 1.615 / 25.9 | element 4, asphere |
| 8 | 4.177 | 0.15 | air | asphere |
| 9 | -1.693 | 0.6 | 1.535 / 56 | element 5, asphere |
| 10 | -0.458 | 0.1 | air | asphere |
| 11 | 9 | 0.27 | 1.535 / 56 | element 6, asphere |
| 12 | 0.536 | 0.4 | air | asphere |
| 13 | infinity | 0.15 | 1.517 / 64.2 | filter |
| 14 | infinity | 0.72 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -7.64101 | -1.09148E-01 | -9.01968E-01 | 9.03942E+00 | -5.47951E+01 | 2.01327E+02 | -4.55321E+02 | 6.1921E+02 | -4.63532E+02 | 1.46733E+02 | 0 | 0 | 0 | 0 | 0 |
| 2 | 10.0246 | -5.66084E-01 | 1.97546E+00 | -2.29786E+01 | 1.52828E+02 | -6.21257E+02 | 1.57528E+03 | -2.4266E+03 | 2.07557E+03 | -7.56204E+02 | 0 | 0 | 0 | 0 | 0 |
| 3 | -2.68723 | -9.20687E-02 | -1.56075E+00 | 1.37074E+01 | -8.68231E+01 | 3.39026E+02 | -8.25676E+02 | 1.23253E+03 | -1.03466E+03 | 3.73969E+02 | 0 | 0 | 0 | 0 | 0 |
| 4 | -4.61443 | 3.19505E-01 | -4.37918E+00 | 3.97811E+01 | -2.78339E+02 | 1.37662E+03 | -4.83432E+03 | 1.23E+04 | -2.27E+04 | 3.07E+04 | -3E+04 | 2.06E+04 | -9.42E+03 | 2.58E+03 | -3.18797E+02 |
| 5 | 0 | 2.2469E+00 | -2.05692E+01 | 8.45584E+00 | 2.07137E+03 | -3.08004E+04 | 2.57E+05 | -1.42E+06 | 5.5E+06 | -1.51E+07 | 2.93E+07 | -3.94E+07 | 3.49E+07 | -1.84E+07 | 4.34E+06 |
| 6 | -71.6111 | 1.85105E+00 | -1.35545E+01 | 9.88917E+00 | 7.10093E+02 | -8.09809E+03 | 5.17191E+04 | -2.22012E+05 | 6.73E+05 | -1.46E+06 | 2.26E+06 | -2.43E+06 | 1.74E+06 | -7.38723E+05 | 1.41791E+05 |
| 7 | -89.3713 | 1.29882E-01 | -4.23606E+00 | 2.79168E+01 | -1.65623E+02 | 9.40091E+02 | -5.00028E+03 | 2.24428E+04 | -7.75878E+04 | 1.96408E+05 | -3.52945E+05 | 4.35501E+05 | -3.49472E+05 | 1.63781E+05 | -3.39419E+04 |
| 8 | 0 | -4.72534E-01 | 9.38554E-01 | -2.0574E+01 | 2.00993E+02 | -1.26776E+03 | 5.5843E+03 | -1.77686E+04 | 4.15954E+04 | -7.16641E+04 | 8.93111E+04 | -7.77501E+04 | 4.45473E+04 | -1.50182E+04 | 2.24949E+03 |
| 9 | -97.9147 | -2.47901E+00 | 2.63994E+01 | -2.32821E+02 | 1.46207E+03 | -6.57775E+03 | 2.12486E+04 | -4.93697E+04 | 8.27024E+04 | -9.97448E+04 | 8.57328E+04 | -5.1215E+04 | 2.0201E+04 | -4.72791E+03 | 4.96875E+02 |
| 10 | -5.27682 | -2.02566E+00 | 1.88898E+01 | -1.32035E+02 | 6.43226E+02 | -2.20334E+03 | 5.38907E+03 | -9.51039E+03 | 1.21679E+04 | -1.12561E+04 | 7.43167E+03 | -3.40526E+03 | 1.02628E+03 | -1.82532E+02 | 1.44877E+01 |
| 11 | -80.012 | 1.39859E+00 | -7.9315E+00 | 2.85564E+01 | -7.43067E+01 | 1.41652E+02 | -1.99505E+02 | 2.0857E+02 | -1.61773E+02 | 9.24149E+01 | -3.82431E+01 | 1.11172E+01 | -2.14739E+00 | 2.46947E-01 | -1.27717E-02 |
| 12 | -5.51255 | 2.46196E-01 | -1.44142E+00 | 3.98357E+00 | -7.50833E+00 | 1.00665E+01 | -9.78348E+00 | 6.96189E+00 | -3.63751E+00 | 1.38855E+00 | -3.81555E-01 | 7.32923E-02 | -9.31953E-03 | 7.03475E-04 | -2.4E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_e2 | focal length of element 2 |  | 1.8553 | mm | 0.01 | printed | powers P2 to P6 in the text of embodiment 1 |
| f_e4 | focal length of element 4 |  | -18.8679 | mm | 0.214 | printed | powers P2 to P6 in the text of embodiment 1 |
| f_e5 | focal length of element 5 |  | 1 | mm | 0.01 | printed | powers P2 to P6 in the text of embodiment 1 |
| f_e6 | focal length of element 6 |  | -1.073 | mm | 0.01 | printed | powers P2 to P6 in the text of embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length and no F-number. From the table the focal length is 2.682 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
