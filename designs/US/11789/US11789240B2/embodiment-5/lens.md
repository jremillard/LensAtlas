# Wide-angle lens, 7 elements, 1.021 mm, f/2

- lens: US11789240B2/embodiment-5
- source: US11789240B2
- example: Embodiment 5, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.021
- f_number: 2
- half_field_deg: 108
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by NIDEC SANKYO CORPORATION from the patent "Wide-angle lens including seven
lenses of --+++-+ refractive powers". It has 7 elements and nine aspheric surfaces. The focal length
is 1.021 mm at f/2, with a half field of 108 degrees.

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
| 1 | 11.85 | 1.8 | 1.871 / 40.73 | element 1 |
| 2 | 2.81 | 1.79 | air |  |
| 3 | 21.109 | 0.61 | 1.544 / 56.4 | element 2, asphere |
| 4 | 1.226 | 1.511 | air | asphere |
| 5 | -41.052 | 0.645 | 1.544 / 56.4 | element 3, asphere |
| 6 | -3.608 | 0.559 | air | asphere |
| 7 | 35.384 | 0.625 | 1.635 / 23.9 | element 4, asphere |
| 8 | -3.636 | 0.05 | air | asphere |
| 9 | infinity | 0.157 | air | stop |
| 10 | 6.33 | 1.2 | 1.697 / 55.46 | element 5 |
| 11 | -3.35 | 0.18 | air |  |
| 12 | -5.73 | 0.51 | 1.635 / 23.9 | element 6, asphere |
| 13 | 0.91 | 2.25 | 1.544 / 56.4 | element 7, asphere |
| 14 | -2.306 | 0.986 | air | asphere |
| 15 | infinity | 0.4 | air | filter |
| 16 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -5.16461E-03 | 2.97096E-03 | -1.12779E-03 | 1.69605E-04 | -9.24708E-06 | 0 |
| 4 | -3.85594 | 2.02517E-01 | -7.83664E-02 | 5.54759E-02 | -1.43828E-02 | -3.40212E-05 | 0 |
| 5 | 0 | 7.1808E-04 | 1.54312E-02 | 4.27755E-03 | -5.97392E-03 | 0 | 0 |
| 6 | 0 | 1.27E-02 | 1.84355E-02 | 1.27283E-03 | -1.01399E-02 | 2.46941E-03 | 0 |
| 7 | 0 | 1.2943E-02 | 2.83444E-02 | -2.19533E-02 | 8.911E-03 | 0 | 0 |
| 8 | 0 | 5.20665E-03 | 2.87756E-02 | -2.59952E-02 | 1.31396E-02 | 0 | 0 |
| 12 | 0 | -2.22912E-02 | -2.24026E-04 | -5.53989E-03 | 2.104E-02 | -2.03506E-02 | 6.17103E-03 |
| 13 | -1 | 5.45916E-02 | -8.55229E-02 | 7.91865E-02 | -3.44941E-02 | 3.84031E-03 | 7.90842E-04 |
| 14 | 0 | 5.56964E-02 | -4.87201E-02 | 4.18221E-02 | -1.79457E-02 | 3.88481E-03 | -3.05248E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.021 | mm | 0.00408 | printed | table 9 in text.md |
| f_element1 | focal length of element 1 in air |  | -4.662 | mm | 0.0373 | printed | table 9 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.419 | mm | 0.0194 | printed | table 9 in text.md |
| f_element3 | focal length of element 3 in air |  | 7.227 | mm | 0.0578 | printed | table 9 in text.md |
| f_element4 | focal length of element 4 in air |  | 5.224 | mm | 0.0418 | printed | table 9 in text.md |
| f_element5 | focal length of element 5 in air |  | 3.312 | mm | 0.0265 | printed | table 9 in text.md |
| f_element6 | focal length of element 6 in air |  | -1.201 | mm | 0.00961 | printed | table 9 in text.md |
| f_element7 | focal length of element 7 in air |  | 1.592 | mm | 0.0127 | printed | table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints no index for the filter. As printed the light focuses 0.134 mm in front of the
  image plane. With glass of index 1.517 there it focuses 0.127 mm behind the last surface; the
  table prints 0.125 mm.
- The light comes from more than 90 degrees to the axis at the edge of the field. Rays were traced
  up to 80 degrees: with that glass the blur is at most 1.7 micrometers.
- The table was read by an AI from the text of the patent and traced before it was taken.
