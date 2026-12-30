# Wide-angle lens, 6 elements, 0.922 mm, f/2

- lens: US12072467B2/embodiment-3
- source: US12072467B2
- example: Embodiment 3, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.922
- f_number: 2
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by NIDEC SANKYO CORPORATION from the patent "Wide-angle lens". It has 6 elements
and seven aspheric surfaces. The focal length is 0.922 mm at f/2, with a half field of 100 degrees.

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
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.33 | 1.6 | 1.871 / 40.5 | element 1 |
| 2 | 3.015 | 1.761 | air |  |
| 3 | 24.075 | 0.6 | 1.544 / 56.4 | element 2, asphere |
| 4 | 1.179 | 1.392 | air | asphere |
| 5 | 15.211 | 1 | 1.635 / 24.2 | element 3, asphere |
| 6 | -2.785 | 0.7 | air | asphere |
| 7 | infinity | 0.068 | air | stop |
| 8 | 9.337 | 1.1 | 1.804 / 46.3 | element 4 |
| 9 | -2.876 | 0.069 | air |  |
| 10 | -26.34 | 0.5 | 1.635 / 24.2 | element 5, asphere |
| 11 | 0.902 | 2.072 | 1.544 / 56.4 | element 6, asphere |
| 12 | -2.071 | 0.1 | air | asphere |
| 13 | infinity | 0.3 | air | infrared cut filter |
| 14 | infinity | 0.769 | air |  |
| 15 | infinity | 0.4 | air | cover of the sensor |
| 16 | infinity | 0.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 8.38266E-03 | -1.82788E-03 | -1.19452E-06 | 2.01383E-05 |
| 4 | -1 | 4.92396E-02 | 4.54456E-03 | 1.36891E-02 | -6.12468E-03 |
| 5 | 0 | -1.24973E-02 | 4.86594E-03 | 1.02227E-03 | -7.37367E-04 |
| 6 | 0 | 3.94928E-03 | 3.77506E-03 | -1.95084E-03 | -8.54624E-05 |
| 10 | 0 | -2.55362E-02 | 3.01286E-04 | 1.14257E-02 | -2.00761E-02 |
| 11 | -1 | 6.60016E-02 | -4.03158E-02 | -8.03035E-03 | 1.76654E-02 |
| 12 | -1 | 3.2807E-02 | -2.02456E-02 | 1.81197E-02 | -6.95663E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.922 | mm | 0.00369 | printed | table 4 in text.md |
| f_element1 | focal length of element 1 in air |  | -4.982 | mm | 0.0399 | printed | table 4 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.299 | mm | 0.0184 | printed | table 4 in text.md |
| f_element3 | focal length of element 3 in air |  | 3.789 | mm | 0.0303 | printed | table 4 in text.md |
| f_element4 | focal length of element 4 in air |  | 2.848 | mm | 0.0228 | printed | table 4 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.364 | mm | 0.0109 | printed | table 4 in text.md |
| f_element6 | focal length of element 6 in air |  | 1.531 | mm | 0.0122 | printed | table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints no index for the filter and the cover. As printed the light focuses 0.239 mm in
  front of the image plane. With glass of index 1.517 there it focuses 0.0697 mm behind the last
  surface; the table prints 0.07 mm.
- The light comes from more than 90 degrees to the axis at the edge of the field. Rays were traced
  up to 80 degrees: with that glass the blur is at most 2.2e+02 micrometers.
- Nearly the same numbers as embodiment 2, designed for a field of 100 instead of 110 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
