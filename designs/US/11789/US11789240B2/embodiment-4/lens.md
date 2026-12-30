# Wide-angle lens, 7 elements, 1.011 mm, f/2.03

- lens: US11789240B2/embodiment-4
- source: US11789240B2
- example: Embodiment 4, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.011
- f_number: 2.03
- half_field_deg: 109
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by NIDEC SANKYO CORPORATION from the patent "Wide-angle lens including seven
lenses of --+++-+ refractive powers". It has 7 elements and nine aspheric surfaces. The focal length
is 1.011 mm at f/2.03, with a half field of 109 degrees.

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
| 1 | 11.85 | 1.8 | 1.871 / 40.73 | element 1 |
| 2 | 2.91 | 1.717 | air |  |
| 3 | 23.043 | 0.6 | 1.544 / 56.4 | element 2, asphere |
| 4 | 1.291 | 1.276 | air | asphere |
| 5 | -13.541 | 0.75 | 1.544 / 56.4 | element 3, asphere |
| 6 | -3.273 | 0.679 | air | asphere |
| 7 | -20.063 | 0.71 | 1.635 / 23.9 | element 4, asphere |
| 8 | -3.188 | 0.056 | air | asphere |
| 9 | infinity | 0.076 | air | stop |
| 10 | 7.74 | 1.32 | 1.697 / 55.46 | element 5 |
| 11 | -2.45 | 0.271 | air |  |
| 12 | -4.136 | 0.5 | 1.635 / 23.9 | element 6, asphere |
| 13 | 0.946 | 2.18 | 1.544 / 56.4 | element 7, asphere |
| 14 | -2.056 | 0.944 | air | asphere |
| 15 | infinity | 0.4 | air | filter |
| 16 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -6.82448E-03 | 3.73911E-03 | -1.15147E-03 | 1.50789E-04 | -7.30801E-06 | 0 |
| 4 | -5.39587 | 2.32631E-01 | -1.17492E-01 | 7.01048E-02 | -7.98133E-03 | -4.17335E-03 | 0 |
| 5 | 0 | 2.29113E-02 | 4.37979E-03 | 1.21716E-02 | -8.91664E-03 | 0 | 0 |
| 6 | 0 | 4.74057E-02 | -5.28192E-03 | 2.05279E-02 | -2.11693E-02 | 5.41203E-03 | 0 |
| 7 | 0 | 4.27102E-02 | -4.22032E-04 | 6.15517E-03 | 0 | 0 | 0 |
| 8 | 0 | 3.38907E-02 | 3.26534E-03 | 8.4934E-03 | 3.83965E-03 | -2.61241E-03 | 0 |
| 12 | 0 | -3.09436E-02 | 3.41185E-02 | -5.25642E-02 | 5.03801E-02 | -2.60337E-02 | 5.67639E-03 |
| 13 | -1 | 5.66189E-04 | -1.14232E-02 | 1.93193E-02 | -2.02628E-02 | 1.27147E-02 | -3.03203E-03 |
| 14 | 0 | 7.16605E-02 | -6.17165E-02 | 5.37377E-02 | -2.41958E-02 | 5.72598E-03 | -5.29799E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.011 | mm | 0.00404 | printed | table 7 in text.md |
| f_element1 | focal length of element 1 in air |  | -4.888 | mm | 0.0391 | printed | table 7 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.54 | mm | 0.0203 | printed | table 7 in text.md |
| f_element3 | focal length of element 3 in air |  | 7.736 | mm | 0.0619 | printed | table 7 in text.md |
| f_element4 | focal length of element 4 in air |  | 5.873 | mm | 0.047 | printed | table 7 in text.md |
| f_element5 | focal length of element 5 in air |  | 2.821 | mm | 0.0226 | printed | table 7 in text.md |
| f_element6 | focal length of element 6 in air |  | -1.168 | mm | 0.00934 | printed | table 7 in text.md |
| f_element7 | focal length of element 7 in air |  | 1.601 | mm | 0.0128 | printed | table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints no index for the filter. As printed the light focuses 0.146 mm in front of the
  image plane. With glass of index 1.517 there it focuses 0.116 mm behind the last surface; the
  table prints 0.125 mm.
- The light comes from more than 90 degrees to the axis at the edge of the field. Rays were traced
  up to 80 degrees: with that glass the blur is at most 1.8 micrometers.
- The table was read by an AI from the text of the patent and traced before it was taken.
