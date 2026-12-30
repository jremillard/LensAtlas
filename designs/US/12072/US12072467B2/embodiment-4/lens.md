# Wide-angle lens, 6 elements, 0.933 mm, f/2

- lens: US12072467B2/embodiment-4
- source: US12072467B2
- example: Embodiment 4, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.933
- f_number: 2
- half_field_deg: 110
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by NIDEC SANKYO CORPORATION from the patent "Wide-angle lens". It has 6 elements
and seven aspheric surfaces. The focal length is 0.933 mm at f/2, with a half field of 110 degrees.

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
- Half field: 110 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.245 | 1.567 | 1.871 / 40.5 | element 1 |
| 2 | 2.972 | 1.785 | air |  |
| 3 | 22.833 | 0.6 | 1.544 / 56.4 | element 2, asphere |
| 4 | 1.202 | 1.406 | air | asphere |
| 5 | 15.209 | 1 | 1.635 / 24.2 | element 3, asphere |
| 6 | -2.776 | 0.682 | air | asphere |
| 7 | infinity | 0.065 | air | stop |
| 8 | 9.31 | 1.1 | 1.804 / 46.3 | element 4 |
| 9 | -2.898 | 0.067 | air |  |
| 10 | -26.257 | 0.5 | 1.635 / 24.2 | element 5, asphere |
| 11 | 0.909 | 2.084 | 1.544 / 56.4 | element 6, asphere |
| 12 | -2.158 | 0.1 | air | asphere |
| 13 | infinity | 0.3 | air | infrared cut filter |
| 14 | infinity | 0.774 | air |  |
| 15 | infinity | 0.4 | air | cover of the sensor |
| 16 | infinity | 0.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 8.33139E-03 | -1.80958E-03 | 3.72217E-06 | 2.03431E-05 |
| 4 | -1 | 5.06134E-02 | 5.11206E-03 | 1.43285E-02 | -5.98319E-03 |
| 5 | 0 | -1.10084E-02 | 4.73599E-03 | 1.26986E-03 | -8.84471E-04 |
| 6 | 0 | 5.07709E-03 | 3.62562E-03 | -2.0708E-03 | -2.4087E-05 |
| 10 | 0 | -2.52681E-02 | 1.21462E-03 | 1.15418E-02 | -1.90604E-02 |
| 11 | -1 | 6.85707E-02 | -3.26943E-02 | -4.13996E-03 | 1.3951E-02 |
| 12 | -1 | 3.27124E-02 | -2.09426E-02 | 1.79191E-02 | -6.95049E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.933 | mm | 0.00373 | printed | table 5 in text.md |
| f_element1 | focal length of element 1 in air |  | -4.892 | mm | 0.0391 | printed | table 5 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.355 | mm | 0.0188 | printed | table 5 in text.md |
| f_element3 | focal length of element 3 in air |  | 3.779 | mm | 0.0302 | printed | table 5 in text.md |
| f_element4 | focal length of element 4 in air |  | 2.863 | mm | 0.0229 | printed | table 5 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.374 | mm | 0.011 | printed | table 5 in text.md |
| f_element6 | focal length of element 6 in air |  | 1.546 | mm | 0.0124 | printed | table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints no index for the filter and the cover. As printed the light focuses 0.243 mm in
  front of the image plane. With glass of index 1.517 there it focuses 0.0659 mm behind the last
  surface; the table prints 0.07 mm.
- The light comes from more than 90 degrees to the axis at the edge of the field. Rays were traced
  up to 80 degrees: with that glass the blur is at most 2.3e+02 micrometers.
- The table was read by an AI from the text of the patent and traced before it was taken.
