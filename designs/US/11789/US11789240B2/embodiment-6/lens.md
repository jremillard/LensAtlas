# Wide-angle lens, 7 elements, 1.018 mm, f/2

- lens: US11789240B2/embodiment-6
- source: US11789240B2
- example: Embodiment 6, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.018
- f_number: 2
- half_field_deg: 108
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by NIDEC SANKYO CORPORATION from the patent "Wide-angle lens including seven
lenses of --+++-+ refractive powers". It has 7 elements and nine aspheric surfaces. The focal length
is 1.018 mm at f/2, with a half field of 108 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 108 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.5 | 1.7 | 1.871 / 40.73 | element 1 |
| 2 | 2.91 | 1.88 | air |  |
| 3 | 9.149 | 0.6 | 1.544 / 56.4 | element 2, asphere |
| 4 | 1.191 | 1.354 | air | asphere |
| 5 | -14.14 | 0.75 | 1.544 / 56.4 | element 3, asphere |
| 6 | -3.818 | 0.381 | air | asphere |
| 7 | -22.25 | 0.722 | 1.635 / 23.9 | element 4, asphere |
| 8 | -2.713 | 0.05 | air | asphere |
| 9 | infinity | 0.13 | air | stop |
| 10 | 7.74 | 1.32 | 1.697 / 55.46 | element 5 |
| 11 | -2.45 | 0.199 | air |  |
| 12 | -3.6 | 0.51 | 1.635 / 23.9 | element 6, asphere |
| 13 | 0.963 | 2.282 | 1.544 / 56.4 | element 7, asphere |
| 14 | -2.141 | 0.98 | air | asphere |
| 15 | infinity | 0.4 | air | filter |
| 16 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -4.51092E-03 | 2.92728E-03 | -1.14938E-03 | 1.63223E-04 | -7.82147E-06 | 0 |
| 4 | -3.711 | 2.1591E-01 | -7.58275E-02 | 5.61909E-02 | -1.28652E-02 | -3.10366E-04 | 0 |
| 5 | 0 | -5.47555E-03 | 1.09203E-02 | 2.71037E-03 | -6.63668E-03 | 0 | 0 |
| 6 | 0 | 1.43606E-02 | 2.2624E-02 | -3.16016E-03 | -9.85165E-03 | 2.97746E-03 | 0 |
| 7 | 0 | 1.4001E-02 | 4.0131E-02 | -1.96461E-02 | 8.38631E-03 | 0 | 0 |
| 8 | 0 | 1.66786E-02 | 2.21644E-02 | -1.03312E-02 | 1.03923E-02 | 0 | 0 |
| 12 | 0 | -2.23667E-02 | 7.48072E-03 | -8.59213E-03 | 1.81642E-02 | -1.67818E-02 | 5.17215E-03 |
| 13 | -1 | 4.72309E-02 | -6.05266E-02 | 5.15225E-02 | -2.02257E-02 | 1.88707E-03 | 3.3069E-04 |
| 14 | 0 | 5.78738E-02 | -4.7313E-02 | 4.12895E-02 | -1.76625E-02 | 3.69776E-03 | -2.59955E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.018 | mm | 0.00407 | printed | table 11 in text.md |
| f_element1 | focal length of element 1 in air |  | -4.748 | mm | 0.038 | printed | table 11 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.585 | mm | 0.0207 | printed | table 11 in text.md |
| f_element3 | focal length of element 3 in air |  | 9.374 | mm | 0.075 | printed | table 11 in text.md |
| f_element4 | focal length of element 4 in air |  | 4.796 | mm | 0.0384 | printed | table 11 in text.md |
| f_element5 | focal length of element 5 in air |  | 2.821 | mm | 0.0226 | printed | table 11 in text.md |
| f_element6 | focal length of element 6 in air |  | -1.147 | mm | 0.00918 | printed | table 11 in text.md |
| f_element7 | focal length of element 7 in air |  | 1.648 | mm | 0.0132 | printed | table 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints no index for the filter. As printed the light focuses 0.15 mm in front of the
  image plane. With glass of index 1.517 there it focuses 0.111 mm behind the last surface; the
  table prints 0.125 mm.
- The light comes from more than 90 degrees to the axis at the edge of the field. Rays were traced
  up to 80 degrees: with that glass the blur is at most 2.2 micrometers.
- The curvature of surface 7 is broken in the text of the patent ("-4.4943 8E-02"); it is the
  reciprocal of the printed radius.
- The table was read by an AI from the text of the patent and traced before it was taken.
