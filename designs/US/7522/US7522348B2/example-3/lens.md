# Zoom projection lens, 11 elements, 0.997 to 1.197 mm, f/1.6

- lens: US7522348B2/example-3
- source: US7522348B2
- example: Table 5 in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 0.997 to 1.197
- f_number: 1.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 11 elements and 4 aspheric surfaces. The focal length is 0.997 to 1.197 mm at f/1.6. The last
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
| 1 | 0.997 | 1.6 | 0.7 | 0.897 | 0.177 | 0.053 | 0.011 | -0.009854583 |
| 2 | 1.092 | not given | 0.598 | 0.578 | 0.601 | 0.048 | 0.011 | -0.0112478 |
| 3 | 1.197 | not given | 0.515 | 0.276 | 1.002 | 0.033 | 0.011 | -0.01387195 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.482 | 0.079 | 1.62299 / 58.2 | element 1 |
| 2 | 1.058 | 0.256 | air |  |
| 3 | 1.189 | 0.122 | 1.53039 / 55.2 | element 2, asphere |
| 4 | 0.782 | d4 | air | asphere |
| 5 | 4.656 | 0.265 | 1.8061 / 40.9 | element 3 |
| 6 | -16.922 | 0.011 | air |  |
| 7 | 3.245 | 0.265 | 1.8061 / 40.9 | element 4 |
| 8 | -7.224 | d8 | air |  |
| 9 | -6.434 | 0.058 | 1.78472 / 25.7 | element 5 |
| 10 | 12.612 | 0.182 | air |  |
| 11 | 4.12 | 0.265 | 1.713 / 53.9 | element 6 |
| 12 | -4.459 | d12 | air |  |
| 13 | 2.185 | 0.053 | 1.62299 / 58.2 | element 7 |
| 14 | 1.296 | 0.235 | air |  |
| 15 | -0.894 | 0.058 | 1.69895 / 30.1 | element 8 |
| 16 | 1.961 | 0.385 | 1.62041 / 60.3 | element 9 |
| 17 | -1.301 | d17 | air |  |
| 18 | 7.847 | 0.224 | 1.53039 / 55.2 | element 10, asphere |
| 19 | -3.563 | d19 | air | asphere |
| 20 | 3.598 | 0.416 | 1.62041 / 60.3 | element 11 |
| 21 | -1.842 | 0.715 | air |  |
| 22 | infinity | 1.313 | 1.51633 / 64.1 | glass block or cover glass |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 3 | -6.0000298 | -2.8654115E-03 | -8.5466024E-02 | -2.1926182E-02 | 7.3061984E-01 | -1.033307E+00 | 4.6909851E-01 |
| 4 | -1.6568687 | 1.566655E-02 | -6.7334943E-01 | 1.0117742E+00 | -4.4457365E-01 | -1.8182238E-01 | 1.1158279E-01 |
| 18 | -5.9956237 | 0 | 1.9317201E-02 | 1.7312138E-02 | 2.5758225E-02 | 1.7343697E-02 | -2.4964598E-02 |
| 19 | 2.2751599 | 0 | 1.0541612E-01 | -4.7545677E-02 | 9.5354593E-02 | 4.8945297E-02 | -5.7074197E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.997 | mm | 0.00399 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 1.092 | mm | 0.00437 | printed | Table 5 in text.md |
| f_3 | focal length | position 3 | 1.197 | mm | 0.00479 | printed | Table 5 in text.md |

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
