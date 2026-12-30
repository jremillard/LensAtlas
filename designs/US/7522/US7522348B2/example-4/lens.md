# Zoom projection lens, 11 elements, 0.996 to 1.196 mm, f/1.7

- lens: US7522348B2/example-4
- source: US7522348B2
- example: Table 7 in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 0.996 to 1.196
- f_number: 1.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 11 elements and 4 aspheric surfaces. The focal length is 0.996 to 1.196 mm at f/1.7. The last
block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d12 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.996 | 1.7 | 0.962 | 0.789 | 0.181 | 0.122 | 0.011 | -0.008025933 |
| 2 | 1.092 | not given | 0.826 | 0.625 | 0.482 | 0.12 | 0.011 | -0.009581358 |
| 3 | 1.196 | not given | 0.715 | 0.476 | 0.77 | 0.093 | 0.011 | -0.01238933 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.653 | 0.079 | 1.62041 / 60.3 | element 1 |
| 2 | 1.039 | 0.285 | air |  |
| 3 | 0.909 | 0.122 | 1.53159 / 55.4 | element 2, asphere |
| 4 | 0.64 | d4 | air | asphere |
| 5 | 4.502 | 0.184 | 1.834 / 37.2 | element 3 |
| 6 | -9.588 | 0.011 | air |  |
| 7 | 4.124 | 0.192 | 1.7859 / 44.2 | element 4 |
| 8 | -7.178 | d8 | air |  |
| 9 | -9.193 | 0.058 | 1.84666 / 23.8 | element 5 |
| 10 | 6.307 | 0.36 | air |  |
| 11 | 3.74 | 0.167 | 1.6968 / 55.5 | element 6 |
| 12 | -3.399 | d12 | air |  |
| 13 | 2.361 | 0.053 | 1.58913 / 61.2 | element 7 |
| 14 | 1.28 | 0.227 | air |  |
| 15 | -0.984 | 0.058 | 1.69895 / 30.1 | element 8 |
| 16 | 1.921 | 0.346 | 1.62041 / 60.3 | element 9 |
| 17 | -1.663 | d17 | air |  |
| 18 | 8.487 | 0.248 | 1.53159 / 55.4 | element 10, asphere |
| 19 | -2.749 | d19 | air | asphere |
| 20 | 3.856 | 0.371 | 1.62041 / 60.3 | element 11 |
| 21 | -1.936 | 0.643 | air |  |
| 22 | infinity | 1.391 | 1.51633 / 64.1 | glass block or cover glass |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | -3.8879369 | 5.3877776E-02 | -2.8640881E-01 | -1.4059855E-01 | 1.2757781E+00 | -1.0470261E+00 | 7.1822822E-03 | -1.0928494E-01 | 3.5055314E-01 |
| 4 | -1.753787 | 9.8741174E-02 | -9.982375E-01 | 1.3718067E+00 | -4.1445488E-01 | -1.2740256E-01 | 2.9208377E-02 | -6.5345847E-01 | 6.6518209E-01 |
| 18 | -1.5061858 | 0 | 5.1671237E-02 | -9.9309339E-02 | 1.0060856E-01 | 3.8960305E-02 | -2.867638E-02 | 1.3189145E-02 | 8.7113197E-03 |
| 19 | 0.9415364 | 0 | 1.0215868E-01 | -2.0234633E-02 | -1.4358487E-02 | 1.2342509E-01 | -5.4236291E-02 | 4.6812977E-02 | -5.3168623E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.996 | mm | 0.00398 | printed | Table 7 in text.md |
| f_2 | focal length | position 2 | 1.092 | mm | 0.00437 | printed | Table 7 in text.md |
| f_3 | focal length | position 3 | 1.196 | mm | 0.00478 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- Only the F-number of the wide end is given, in the text. The field is not given.
- The printed focal lengths are for an object at infinity. The table also gives a reduction ratio of
  about 0.01, which is an object about 100 focal lengths away; the image is then at the last
  surface.
- Thickness d19 is only called "Variable (D19)"; its values are not in the table. The sum of the
  four printed spaces is constant, so d19 does not change. Used is 0.011, the smallest gap of the
  table. The printed focal lengths then agree to 0.2 %.
- Surface 13 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
