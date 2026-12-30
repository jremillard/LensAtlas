# Miniature camera lens, 8 elements, 2.96 mm

- lens: US11550130B2/embodiment-2
- source: US11550130B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.96
- f_number: not given
- half_field_deg: 37.24
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing module including six lenses of −+−++−, −+++−+, −++++−, −+++−− or +−+−++ refractive
powers". It has 8 elements and 10 aspheric surfaces. The focal length is 2.96 mm, with a half field
of 37.24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.125 behind surface 7, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 37.242 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.597402597 | 1 | 1.911 / 35.26 | element 1 |
| 2 | infinity | 0.248 | air |  |
| 3 | infinity | -0.008 | air |  |
| 4 | 5.330243181 | 0.604 | 1.535 / 55.8 | element 2, asphere |
| 5 | -1.674750392 | 0.03 | air | asphere |
| 6 | infinity | 2.572 | 2.001 / 25.44 | element 3 |
| 7 | infinity | 0.25 | air |  |
| 8 | 3.910517902 | 0.598 | 1.535 / 55.8 | element 4, asphere |
| 9 | 13.01885817 | 0.05 | air | asphere |
| 10 | 10.54145897 | 0.782 | 1.535 / 55.8 | element 5, asphere |
| 11 | -2.072042239 | 0.438 | air | asphere |
| 12 | -0.462939867 | 0.458 | 1.661 / 20.39 | element 6, asphere |
| 13 | -0.999163401 | 0.104 | air | asphere |
| 14 | 6.491685014 | 0.489 | 1.535 / 55.8 | element 7, asphere |
| 15 | -2.283209799 | 0.577 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.13 | element 8 |
| 17 | infinity | 0.438 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -91.14486 | 3.223118E-02 | -1.565256E-01 | 1.585834E-01 | -1.725854E-01 |
| 5 | 1.544104 | 5.395072E-02 | -1.289258E-02 | 1.964808E-02 | -1.779371E-02 |
| 8 | 1.733703 | 3.26911E-02 | -2.10947E-03 | -2.688239E-03 | 3.903151E-04 |
| 9 | 40.6452 | -1.797208E-03 | -1.691725E-02 | 1.145517E-02 | -2.249406E-03 |
| 10 | 41.33599 | -1.416176E-03 | -3.321817E-02 | 1.450439E-02 | -5.159378E-04 |
| 11 | -9.889533 | -8.172352E-02 | 1.155855E-01 | -6.586687E-02 | 1.3273E-02 |
| 12 | -1.936349 | 1.469856E-01 | -5.03061E-02 | 1.426986E-02 | -2.578291E-03 |
| 13 | -2.455257 | 2.343976E-01 | -9.420419E-02 | -2.997763E-03 | 1.097607E-02 |
| 14 | 13.64118 | -4.997522E-01 | 4.901576E-01 | -2.468734E-01 | 4.912982E-02 |
| 15 | -1.996946 | -3.131254E-01 | 2.837742E-01 | -8.930753E-02 | 1.03388E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.96 | mm | 0.0118 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
