# Miniature camera lens, 5 elements, 3.09 mm, f/2.48

- lens: US12487435B2/embodiment-5
- source: US12487435B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.09
- f_number: 2.48
- half_field_deg: 44.12
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens from the patent "Optical lens assembly and photographing module". It has 5
elements and 10 aspheric surfaces. The focal length is 3.09 mm at f/2.48, with a half field of 44.12
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.12 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.226 | air | stop |
| 2 | 0.93 | 0.406 | 1.545 / 56 | element 1, asphere |
| 3 | 2.871 | 0.043 | air | asphere |
| 4 | 26.54 | 0.199 | 1.671 / 19.2 | element 2, asphere |
| 5 | 6.159 | 0.239 | air | asphere |
| 6 | -3.62 | 0.226 | 1.661 / 20.4 | element 3, asphere |
| 7 | -4.394 | 0.369 | air | asphere |
| 8 | -2.525 | 0.566 | 1.545 / 56 | element 4, asphere |
| 9 | -0.838 | 0.273 | air | asphere |
| 10 | -1.346 | 0.222 | 1.545 / 56 | element 5, asphere |
| 11 | 2.171 | 0.412 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.79695 | 1.2187E-02 | 2.0486E+00 | -2.0219E+01 | 1.4023E+02 | -7.0246E+02 | 2.4219E+03 | -5.3075E+03 |
| 3 | -83.378 | 3.7917E-01 | -5.0401E+00 | 4.532E+01 | -3.0798E+02 | 1.3234E+03 | -3.4754E+03 | 5.3201E+03 |
| 4 | 97.46 | -6.3669E-02 | 1.8957E+00 | -2.3865E+01 | 2.1808E+02 | -1.2837E+03 | 4.9364E+03 | -1.1844E+04 |
| 5 | 36.248 | 3.8969E-02 | 5.0859E+00 | -6.4848E+01 | 5.3764E+02 | -2.569E+03 | 6.9558E+03 | -9.2343E+03 |
| 6 | 35.343 | -1.4693E-01 | -2.2637E+00 | 3.0734E+01 | -2.1297E+02 | 7.4089E+02 | -5.9985E+02 | -4.1362E+03 |
| 7 | -14.616 | -2.3433E-01 | 1.0231E-01 | -6.9221E-01 | 6.4626E+00 | -2.4329E+01 | 5.033E+01 | -5.4614E+01 |
| 8 | 1.1696 | -1.6509E-01 | 9.4838E-03 | 5.3412E-02 | 2.5792E-01 | -3.4783E-01 | 1.7213E-01 | -4.1245E-02 |
| 9 | -2.9231 | -5.3588E-02 | -2.1168E-01 | 5.424E-01 | -4.4921E-01 | 2.2406E-01 | -1.219E-01 | 6.3947E-02 |
| 10 | -10.838 | -2.0722E-01 | 2.0235E-01 | -6.8072E-02 | -1.263E-02 | 2.0498E-02 | -8.4065E-03 | 1.7904E-03 |
| 11 | -30.142 | -8.5559E-02 | -2.131E-03 | 5.3303E-02 | -5.6831E-02 | 3.1176E-02 | -1.0096E-02 | 1.9258E-03 |

| surface | A18 | A20 | A22 | A24 |
|---|---|---|---|---|
| 2 | 6.4912E+03 | -3.3568E+03 | 9.9006E+00 | -7.3978E+00 |
| 3 | -4.3064E+03 | 1.5056E+03 | -1.4371E+01 | -1.256E+02 |
| 4 | 1.5978E+04 | -9.0512E+03 | -1.8764E+00 | -2.7546E+02 |
| 5 | 2.5497E+03 | 4.5114E+03 | 2.0918E+01 | -1.5882E+03 |
| 6 | 1.3149E+04 | -1.2047E+04 | 1.2074E+02 | -2.1002E+02 |
| 7 | 2.6058E+01 | -3.4852E+00 | 9.2813E-02 | 4.796E-01 |
| 8 | 5.7124E-03 | -5.4746E-04 | 0 | 0 |
| 9 | -1.9046E-02 | 2.2057E-03 | 0 | 0 |
| 10 | -2.0177E-04 | 9.5348E-06 | 0 | 0 |
| 11 | -1.9887E-04 | 8.5488E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.09 | mm | 0.0124 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
