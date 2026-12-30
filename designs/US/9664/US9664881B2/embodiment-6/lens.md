# Miniature camera lens, 6 elements, 4.74 mm, f/2

- lens: US9664881B2/embodiment-6
- source: US9664881B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.74
- f_number: 2
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by HOYA CORPORATION from the patent "Imaging optical system". It has 6
elements and 12 aspheric surfaces. The focal length is 4.74 mm at f/2, with a half field of 37.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.52 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.547 | 0.71 | 1.4971 / 81.6 | element 1, asphere |
| 2 | 4.571 | 0.1 | air | asphere |
| 3 | 2.859 | 0.25 | 1.82115 / 24.1 | element 2, asphere |
| 4 | 2.337 | 0.7 | air | asphere |
| 5 | -153.142 | 0.35 | 1.54358 / 55.7 | element 3, asphere |
| 6 | -4176 | 0.35 | air | asphere |
| 7 | 8.326 | 0.39 | 1.54358 / 55.7 | element 4, asphere |
| 8 | -666.66 | 0.31 | air | asphere |
| 9 | 88.417 | 0.46 | 1.65348 / 23.9 | element 5, asphere |
| 10 | 245.127 | 0.12 | air | asphere |
| 11 | 2.547 | 0.38 | 1.53484 / 55.7 | element 6, asphere |
| 12 | 1.409 | 0.48 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.638 | 2.51139E-02 | -3.63386E-03 | 1.329E-02 | -7.71279E-03 | 1.97803E-03 | 0 |
| 2 | 0 | -7.95221E-02 | 4.37704E-02 | 3.9349E-03 | -1.71813E-02 | 6.48593E-03 | 0 |
| 3 | -1 | -6.2765E-02 | 5.47239E-03 | 9.33213E-02 | -8.35396E-02 | 2.74216E-02 | 0 |
| 4 | 1.89 | -1.55203E-02 | -4.6871E-02 | 2.1966E-01 | -2.33209E-01 | 1.11887E-01 | 0 |
| 5 | 0 | -8.15542E-02 | 3.809E-02 | -3.35865E-02 | 2.28676E-02 | -3.52597E-03 | 0 |
| 6 | -25.2 | -1.12462E-01 | 3.25719E-02 | -3.07004E-02 | 2.44635E-02 | -4.69688E-03 | 0 |
| 7 | 0 | -4.63028E-02 | 4.25173E-03 | -3.1889E-02 | 1.54249E-02 | -2.17794E-03 | 0 |
| 8 | 0 | -9.91154E-03 | -2.05615E-02 | 1.00582E-02 | -1.98308E-03 | 1.14744E-04 | 0 |
| 9 | -5.25 | -1.00596E-02 | -1.18042E-01 | 8.51807E-02 | -2.63969E-02 | 3.94037E-03 | -2.32281E-04 |
| 10 | -30 | -3.95957E-02 | -3.74162E-02 | 2.03739E-02 | -4.02267E-03 | 3.78066E-04 | -1.47354E-05 |
| 11 | -76.8 | -1.50707E-01 | 4.70937E-02 | -6.51887E-03 | 4.41444E-04 | -1.18683E-05 | -1.15281E-08 |
| 12 | -11.84 | -6.116E-02 | 1.65534E-02 | -2.66034E-03 | 2.01267E-04 | -4.64913E-06 | -9.29383E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.74 | mm | 0.019 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere of surface 8: the patent prints A10 = -1.98308E-02. With that the image height is 2.59 mm
  and the edge of the field is blurred. With -1.98308E-03 it is the printed 3.80 mm and the image is
  sharp, so that is used.
