# Wide-angle lens, 7 elements, 1.023 mm, f/2.02

- lens: US11789240B2/embodiment-1
- source: US11789240B2
- example: Embodiment 1, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.023
- f_number: 2.02
- half_field_deg: 115
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by NIDEC SANKYO CORPORATION from the patent "Wide-angle lens including seven
lenses of --+++-+ refractive powers". It has 7 elements and nine aspheric surfaces. The focal length
is 1.023 mm at f/2.02, with a half field of 115 degrees.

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
- Half field: 115 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.42 | 1.51 | 1.871 / 40.73 | element 1 |
| 2 | 3.35 | 2.05 | air |  |
| 3 | 40.687 | 0.6 | 1.544 / 56.4 | element 2, asphere |
| 4 | 1.222 | 1.427 | air | asphere |
| 5 | -11.789 | 0.689 | 1.544 / 56.4 | element 3, asphere |
| 6 | -2.855 | 0.597 | air | asphere |
| 7 | -13.315 | 0.778 | 1.635 / 23.9 | element 4, asphere |
| 8 | -2.589 | -0.039 | air | asphere |
| 9 | infinity | 0.257 | air | stop |
| 10 | 15.15 | 1.288 | 1.697 / 55.46 | element 5 |
| 11 | -2.501 | 0.101 | air |  |
| 12 | -5.143 | 0.5 | 1.635 / 23.9 | element 6, asphere |
| 13 | 1.018 | 2.362 | 1.544 / 56.4 | element 7, asphere |
| 14 | -2.561 | 0.965 | air | asphere |
| 15 | infinity | 0.4 | air | filter |
| 16 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -7.34647E-04 | 0 | 0 | 0 | 0 |
| 4 | -1 | 3.34909E-02 | 1.52429E-02 | -3.29328E-03 | 2.82298E-03 | -4.88754E-04 |
| 5 | 0 | -1.05901E-02 | 2.28744E-02 | -5.12306E-03 | 0 | 0 |
| 6 | 0 | 4.60516E-02 | 1.35719E-02 | 0 | 0 | 0 |
| 7 | 0 | 6.96916E-02 | 5.26973E-04 | 4.37857E-03 | 2.92148E-03 | 0 |
| 8 | 0 | 4.8513E-02 | 1.07658E-02 | -5.94177E-03 | 1.11565E-02 | 0 |
| 12 | 0 | 1.37213E-02 | -3.80723E-02 | 1.79956E-02 | -7.87537E-04 | -1.30556E-03 |
| 13 | -1 | 2.47704E-01 | -2.97167E-01 | 1.73181E-01 | -4.77496E-02 | 4.65741E-03 |
| 14 | 0 | 2.4379E-02 | -1.73998E-02 | 1.34046E-02 | -4.35536E-03 | 5.7351E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.023 | mm | 0.00409 | printed | table 1 in text.md |
| f_element1 | focal length of element 1 in air |  | -5.963 | mm | 0.0477 | printed | table 1 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.328 | mm | 0.0186 | printed | table 1 in text.md |
| f_element3 | focal length of element 3 in air |  | 6.742 | mm | 0.0539 | printed | table 1 in text.md |
| f_element4 | focal length of element 4 in air |  | 4.923 | mm | 0.0394 | printed | table 1 in text.md |
| f_element5 | focal length of element 5 in air |  | 3.175 | mm | 0.0254 | printed | table 1 in text.md |
| f_element6 | focal length of element 6 in air |  | -1.297 | mm | 0.0104 | printed | table 1 in text.md |
| f_element7 | focal length of element 7 in air |  | 1.745 | mm | 0.014 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints no index for the filter. As printed the light focuses 0.141 mm in front of the
  image plane. With glass of index 1.517 there it focuses 0.12 mm behind the last surface; the table
  prints 0.125 mm.
- The light comes from more than 90 degrees to the axis at the edge of the field. Rays were traced
  up to 80 degrees: with that glass the blur is at most 1.7 micrometers.
- The table was read by an AI from the text of the patent and traced before it was taken.
