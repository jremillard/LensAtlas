# Wide-angle lens, 6 elements, 0.945 mm, f/2.04

- lens: US11579420B2/embodiment-4
- source: US11579420B2
- example: Embodiment 4, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.945
- f_number: 2.04
- half_field_deg: 106.5
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by NIDEC SANKYO CORPORATION from the patent "Wide-angle lens". It has 6 elements
and seven aspheric surfaces. The focal length is 0.945 mm at f/2.04, with a half field of 106.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 106.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.875 | 1.743 | 1.876 / 40.5 | element 1 |
| 2 | 2.752 | 1.773 | air |  |
| 3 | -23.346 | 0.6 | 1.546 / 56.2 | element 2, asphere |
| 4 | 1.542 | 1.033 | air | asphere |
| 5 | -12.117 | 1.412 | 1.641 / 23.9 | element 3, asphere |
| 6 | -2.01 | 0.248 | air | asphere |
| 7 | infinity | 0.129 | air | stop |
| 8 | 6.667 | 1.24 | 1.7 / 55.3 | element 4 |
| 9 | -2.411 | 0.104 | air |  |
| 10 | -4.19 | 0.5 | 1.641 / 23.9 | element 5, asphere |
| 11 | 1.458 | 1.912 | 1.546 / 56.2 | element 6, asphere |
| 12 | -1.894 | 0.05 | air | asphere |
| 13 | infinity | 0.88 | air | infrared cut filter |
| 14 | infinity | 0.7 | air |  |
| 15 | infinity | 0.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 7.72251E-06 | 0 | 0 | 0 |
| 4 | -1.50814 | 8.8401E-03 | 4.00497E-02 | -2.16892E-02 | -5.36846E-03 | 5.82333E-03 |
| 5 | 0 | -3.50614E-02 | 1.56806E-02 | -2.75038E-02 | 1.45123E-02 | 3.29581E-04 |
| 6 | 0 | 1.88613E-02 | 1.76225E-02 | -2.11391E-02 | -2.26131E-03 | 1.12143E-02 |
| 10 | 0 | 6.99611E-02 | -1.13182E-01 | 1.05786E-01 | -6.36463E-02 | 1.95813E-02 |
| 11 | 0.0732395 | 6.053E-01 | -8.02068E-01 | 5.06018E-01 | -1.54055E-01 | 1.16737E-02 |
| 12 | -1.2712 | 3.3229E-02 | -2.77814E-02 | 3.5079E-02 | -1.6737E-02 | 3.88748E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.945 | mm | 0.00378 | printed | table 5 in text.md |
| f_element1 | focal length of element 1 in air |  | -4.49 | mm | 0.0359 | printed | table 5 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.626 | mm | 0.021 | printed | table 5 in text.md |
| f_element3 | focal length of element 3 in air |  | 3.563 | mm | 0.0285 | printed | table 5 in text.md |
| f_element4 | focal length of element 4 in air |  | 2.681 | mm | 0.0214 | printed | table 5 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.631 | mm | 0.013 | printed | table 5 in text.md |
| f_element6 | focal length of element 6 in air |  | 1.889 | mm | 0.0151 | printed | table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints no index for the filter and the cover. As printed the light focuses 0.232 mm in
  front of the image plane. With glass of index 1.517 there it focuses 0.137 mm behind the last
  surface; the table prints 0.07 mm.
- The light comes from more than 90 degrees to the axis at the edge of the field. Rays were traced
  up to 80 degrees: with that glass the blur is at most 11 micrometers.
- The table of the aspheric terms numbers the last three surfaces 11, 12, 13. By their curvatures
  they are the surfaces 10, 11, 12.
- The table was read by an AI from the text of the patent and traced before it was taken.
