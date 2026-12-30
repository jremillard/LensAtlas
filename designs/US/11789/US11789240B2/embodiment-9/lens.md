# Wide-angle lens, 7 elements, 1.019 mm, f/2.012

- lens: US11789240B2/embodiment-9
- source: US11789240B2
- example: Embodiment 9, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.019
- f_number: 2.012
- half_field_deg: 108.004
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by NIDEC SANKYO CORPORATION from the patent "Wide-angle lens including seven
lenses of --+++-+ refractive powers". It has 7 elements and nine aspheric surfaces. The focal length
is 1.019 mm at f/2.012, with a half field of 108.004 degrees.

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
- Half field: 108.004 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.1 | 1.73 | 1.871 / 40.73 | element 1 |
| 2 | 2.91 | 1.765 | air |  |
| 3 | 7.693 | 0.6 | 1.544 / 56.4 | element 2, asphere |
| 4 | 1.237 | 1.517 | air | asphere |
| 5 | -6.607 | 0.85 | 1.544 / 56.4 | element 3, asphere |
| 6 | -3.507 | 0.202 | air | asphere |
| 7 | -12.641 | 0.7 | 1.635 / 23.9 | element 4, asphere |
| 8 | -3.228 | 0.05 | air | asphere |
| 9 | infinity | 0.129 | air | stop |
| 10 | 5 | 1.36 | 1.697 / 55.46 | element 5 |
| 11 | -2.58 | 0.26 | air |  |
| 12 | -3.864 | 0.55 | 1.635 / 23.9 | element 6, asphere |
| 13 | 0.98 | 2.19 | 1.544 / 56.4 | element 7, asphere |
| 14 | -2.151 | 0.969 | air | asphere |
| 15 | infinity | 0.4 | air | filter |
| 16 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.79733E-03 | -1.14149E-03 | -6.11588E-05 | 1.50045E-05 | 3.90615E-08 |
| 4 | -4 | 2.151E-01 | -8.02378E-02 | 4.96308E-02 | -1.37651E-02 | 1.87863E-04 |
| 5 | 0 | -1.09624E-02 | -8.73052E-03 | 2.50539E-03 | -1.94316E-04 | -2.18386E-04 |
| 6 | 0 | 4.64269E-03 | 4.90763E-03 | 2.37631E-03 | 4.68175E-04 | 1.19525E-03 |
| 7 | 0 | 1.02155E-02 | 7.50888E-03 | 1.14133E-02 | 6.53638E-04 | 0 |
| 8 | 0 | 7.49234E-03 | 1.54584E-03 | 1.36753E-02 | -1.98505E-03 | 0 |
| 12 | 0 | -3.14257E-02 | 2.35226E-03 | 3.38366E-03 | -2.0001E-03 | 6.86525E-04 |
| 13 | -1 | 3.07479E-02 | -4.89661E-02 | 2.7927E-02 | -5.22149E-03 | -1.20343E-04 |
| 14 | 0 | 4.79842E-02 | -2.97957E-02 | 2.26165E-02 | -7.19858E-03 | 9.87041E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.019 | mm | 0.00408 | printed | table 17 in text.md |
| f_element1 | focal length of element 1 in air |  | -4.823 | mm | 0.0386 | printed | table 17 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.8 | mm | 0.0224 | printed | table 17 in text.md |
| f_element3 | focal length of element 3 in air |  | 12.527 | mm | 0.1 | printed | table 17 in text.md |
| f_element4 | focal length of element 4 in air |  | 6.634 | mm | 0.0531 | printed | table 17 in text.md |
| f_element5 | focal length of element 5 in air |  | 2.636 | mm | 0.0211 | printed | table 17 in text.md |
| f_element6 | focal length of element 6 in air |  | -1.179 | mm | 0.00943 | printed | table 17 in text.md |
| f_element7 | focal length of element 7 in air |  | 1.642 | mm | 0.0131 | printed | table 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints no index for the filter. As printed the light focuses 0.125 mm in front of the
  image plane. With glass of index 1.517 there it focuses 0.136 mm behind the last surface; the
  table prints 0.125 mm.
- The light comes from more than 90 degrees to the axis at the edge of the field. Rays were traced
  up to 80 degrees: with that glass the blur is at most 2 micrometers.
- The table was read by an AI from the text of the patent and traced before it was taken.
