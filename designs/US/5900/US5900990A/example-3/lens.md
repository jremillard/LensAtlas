# Zoom lens, 4 elements, 35.8 to 102.8 mm, f/4.6 to 9.4

- lens: US5900990A/example-3
- source: US5900990A
- example: Table 3 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.8 to 102.8
- f_number: 4.6 to 9.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens of only four single lenses for compact cameras by Minolta, from the patent "Zoom lens
system". It has a positive front group and a negative rear group, which come closer to each other
for the long focal lengths.. One lens is made of plastic.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the table. Use surface 4. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 |
|---|---|---|---|---|
| 1 | 35.8 | 4.6 | 18.622 | 5.396224 |
| 2 | 55 | 5.5 | 10.938 | 22.8868 |
| 3 | 102.8 | 9.4 | 4.275 | 66.44206 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.375 | 2.5 | 1.92248 / 20.88 | element 1, asphere |
| 2 | 18.127 | 4.4 | air | asphere |
| 3 | 74.878 | 4.9 | 1.51763 / 53.47 | element 2 |
| 4 | -13.208 | d4 | air |  |
| 5 | -37.055 | 3.3 | 1.5251 / 56.38 | element 3, asphere |
| 6 | -22.864 | 4.88 | air | asphere |
| 7 | -11.633 | 1 | 1.7725 / 49.77 | element 4 |
| 8 | -42.323 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | -1.548505E-04 | 0 | -8.0285E-07 | 0 | 3.7916167E-09 | 0 | 4.5141001E-11 | 0 | -1.8750895E-12 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | -1.2356275E-04 | 0 | -7.3232319E-07 | 0 | 2.2696484E-08 | 0 | -1.9490629E-10 | 0 | -1.0299568E-12 | 0 | 3.0846068E-15 | 0 | 1.5134404E-17 |
| 5 | 0 | -2.8556609E-04 | 1.893556E-04 | -4.017857E-05 | 4.8400045E-06 | 9.4608235E-08 | -4.6102655E-08 | -7.1891077E-10 | 3.1732571E-10 | 7.3022533E-12 | -1.7633573E-12 | 3.3841061E-16 | 5.936587E-16 | 9.7281019E-17 | 1.16619E-17 |
| 6 | 0 | -3.0357157E-04 | 1.0308121E-04 | -1.3487968E-05 | -2.548833E-07 | 4.3955091E-08 | 5.4688162E-08 | -7.9663427E-09 | 1.4037371E-11 | 3.4733023E-11 | -3.910974E-13 | -6.52798E-14 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.8 | mm | 0.143 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 102.8 | mm | 0.411 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms go up to the 16th power and some of them are odd: z has terms in r^3, r^5 and
  so on.
- The table was read by an AI from the text of the patent and traced before it was taken.
