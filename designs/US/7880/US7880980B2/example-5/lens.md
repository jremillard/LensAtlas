# Miniature camera lens, 4 elements, 4.639 mm, f/2.8

- lens: US7880980B2/example-5
- source: US7880980B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.639
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Seiko Precision, Inc. from the patent "Imaging lens, and imaging device
and mobile terminal apparatus using the same". It has 4 elements and 8 aspheric surfaces. The focal
length is 4.639 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.041 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.331 | 0.744 | 1.53367 / 56 | 2 in the patent, element 1, asphere |
| 2 | -7.73 | 0.082 | air | 3 in the patent, asphere |
| 3 | 4.908 | 0.33 | 1.6133 / 27 | 4 in the patent, element 2, asphere |
| 4 | 1.976 | 1.102 | air | 5 in the patent, asphere |
| 5 | -3.679 | 0.834 | 1.53367 / 56 | 6 in the patent, element 3, asphere |
| 6 | -1.029 | 0.168 | air | 7 in the patent, asphere |
| 7 | 3.323 | 0.4 | 1.53367 / 56 | 8 in the patent, element 4, asphere |
| 8 | 0.917 | 0.6 | air | 9 in the patent, asphere |
| 9 | infinity | 0.21 | 1.51893 / 64.2 | 10 in the patent |
| 10 | infinity | 1.105 | air | 11 in the patent |
| 11 | infinity | -0.001759 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.627124719 | -6.076292E-03 | -1.554251E-02 | 7.307007E-03 | -8.353481E-03 | -6.90151E-04 | 0 | 0 |
| 2 | 47.12870907 | -7.494097E-03 | -1.1294447E-02 | 1.1847031E-02 | 1.0751986E-02 | -5.072631E-03 | 0 | 0 |
| 3 | 8.862108872 | -5.2663425E-02 | -2.0553872E-02 | 6.2249167E-02 | -1.9046364E-02 | 1.453947E-03 | 3.57235E-04 | -2.799742E-03 |
| 4 | 1.226249583 | -5.5331583E-02 | -2.1687259E-02 | 3.7349708E-02 | -1.2057183E-02 | -5.57588E-04 | -1.42943E-04 | -1.133818E-03 |
| 5 | 3.788786669 | 5.1818418E-02 | -3.5361233E-02 | 2.2329655E-02 | -5.782364E-03 | 9.88604E-04 | -3.7167E-05 | -5.09315E-06 |
| 6 | -4.731980572 | -4.8440986E-02 | 1.9396112E-02 | -7.028273E-03 | 4.592618E-03 | -8.33259E-04 | 7.87387E-06 | -9.9263E-07 |
| 7 | -4.229112555 | -9.0663633E-02 | 1.8260324E-02 | 5.35534E-05 | -3.86817E-04 | 2.1789E-05 | 4.9452E-07 | 1.1086E-07 |
| 8 | -5.227907412 | -5.997732E-02 | 1.5210502E-02 | -3.241923E-03 | 4.49573E-04 | -3.16807E-05 | -3.99E-08 | 4.485E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.639 | mm | 0.0186 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
