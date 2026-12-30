# Wide-angle lens, 7 elements, 1.026 mm, f/2.02

- lens: US11789240B2/embodiment-3
- source: US11789240B2
- example: Embodiment 3, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.026
- f_number: 2.02
- half_field_deg: 109
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by NIDEC SANKYO CORPORATION from the patent "Wide-angle lens including seven
lenses of --+++-+ refractive powers". It has 7 elements and nine aspheric surfaces. The focal length
is 1.026 mm at f/2.02, with a half field of 109 degrees.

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
- Half field: 109 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.171 | 1.3 | 1.871 / 40.73 | element 1 |
| 2 | 3.204 | 1.815 | air |  |
| 3 | 35.057 | 0.6 | 1.544 / 56.4 | element 2, asphere |
| 4 | 1.388 | 1.422 | air | asphere |
| 5 | -5.882 | 0.763 | 1.544 / 56.4 | element 3, asphere |
| 6 | -2.425 | 0.839 | air | asphere |
| 7 | -6.368 | 0.718 | 1.635 / 23.9 | element 4, asphere |
| 8 | -2.397 | -0.037 | air | asphere |
| 9 | infinity | 0.347 | air | stop |
| 10 | 7.103 | 1.3 | 1.697 / 55.46 | element 5 |
| 11 | -2.839 | 0.135 | air |  |
| 12 | -4.077 | 0.5 | 1.635 / 23.9 | element 6, asphere |
| 13 | 1.068 | 2.213 | 1.544 / 56.4 | element 7, asphere |
| 14 | -2.294 | 0.963 | air | asphere |
| 15 | infinity | 0.4 | air | filter |
| 16 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -7.73953E-04 | -2.76248E-05 | 0 | 0 | 0 | 0 |
| 4 | -1 | 1.69157E-02 | 2.83585E-02 | -1.0817E-02 | 3.74135E-03 | 0 | 0 |
| 5 | 0 | 4.77013E-03 | 1.28269E-02 | -6.95368E-04 | 2.73435E-05 | 0 | 0 |
| 6 | 0 | 4.3859E-02 | 3.36563E-03 | 2.29705E-03 | -1.23857E-05 | 0 | 0 |
| 7 | 0 | 5.20793E-02 | -9.74604E-03 | 8.85677E-03 | -7.73714E-05 | 0 | 0 |
| 8 | 0 | 3.75209E-02 | -1.18387E-03 | 4.43504E-03 | 9.66329E-04 | 0 | 0 |
| 12 | 0 | 1.12258E-02 | -2.18878E-02 | 3.37862E-04 | 9.82658E-03 | -3.53648E-03 | -1.65685E-04 |
| 13 | -1 | 1.84892E-01 | -2.17248E-01 | 1.49413E-01 | -7.49877E-02 | 2.96657E-02 | -5.71297E-03 |
| 14 | 0 | 6.08264E-02 | -6.37284E-02 | 5.78846E-02 | -2.6694E-02 | 6.28648E-03 | -5.86821E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.026 | mm | 0.0041 | printed | table 5 in text.md |
| f_element1 | focal length of element 1 in air |  | -5.584 | mm | 0.0447 | printed | table 5 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.673 | mm | 0.0214 | printed | table 5 in text.md |
| f_element3 | focal length of element 3 in air |  | 7.039 | mm | 0.0563 | printed | table 5 in text.md |
| f_element4 | focal length of element 4 in air |  | 5.655 | mm | 0.0452 | printed | table 5 in text.md |
| f_element5 | focal length of element 5 in air |  | 3.076 | mm | 0.0246 | printed | table 5 in text.md |
| f_element6 | focal length of element 6 in air |  | -1.284 | mm | 0.0103 | printed | table 5 in text.md |
| f_element7 | focal length of element 7 in air |  | 1.744 | mm | 0.014 | printed | table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints no index for the filter. As printed the light focuses 0.143 mm in front of the
  image plane. With glass of index 1.517 there it focuses 0.119 mm behind the last surface; the
  table prints 0.125 mm.
- The light comes from more than 90 degrees to the axis at the edge of the field. Rays were traced
  up to 80 degrees: with that glass the blur is at most 1.5 micrometers.
- The table was read by an AI from the text of the patent and traced before it was taken.
