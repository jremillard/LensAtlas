# Wide-angle lens, 6 elements, 0.913 mm, f/2

- lens: US11579420B2/embodiment-3
- source: US11579420B2
- example: Embodiment 3, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.913
- f_number: 2
- half_field_deg: 106
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by NIDEC SANKYO CORPORATION from the patent "Wide-angle lens". It has 6 elements
and seven aspheric surfaces. The focal length is 0.913 mm at f/2, with a half field of 106 degrees.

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
- Half field: 106 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.29 | 1.3 | 1.876 / 40.5 | element 1 |
| 2 | 2.96 | 1.767 | air |  |
| 3 | 182.59 | 0.6 | 1.546 / 56.2 | element 2, asphere |
| 4 | 1.452 | 1.589 | air | asphere |
| 5 | -7.546 | 1.09 | 1.641 / 23.9 | element 3, asphere |
| 6 | -2.049 | 0.434 | air | asphere |
| 7 | infinity | 0.06 | air | stop |
| 8 | 12.69 | 1.24 | 1.7 / 55.3 | element 4 |
| 9 | -2.45 | 0.19 | air |  |
| 10 | -13.688 | 0.5 | 1.641 / 23.9 | element 5, asphere |
| 11 | 1.056 | 2.062 | 1.546 / 56.2 | element 6, asphere |
| 12 | -2.172 | 0.1 | air | asphere |
| 13 | infinity | 0.3 | air | infrared cut filter |
| 14 | infinity | 0.748 | air |  |
| 15 | infinity | 0.4 | air | cover of the sensor |
| 16 | infinity | 0.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.79452E-02 | -3.36621E-03 | 2.78528E-04 | -1.42651E-05 | 1.6259E-07 | -2.47672E-08 |
| 4 | -0.03581 | -1.40813E-02 | 4.02374E-02 | -3.366E-02 | 1.37146E-02 | -2.23352E-03 | -2.21899E-04 |
| 5 | 0 | -3.10973E-02 | 1.44718E-02 | -5.68787E-05 | -4.39605E-04 | 6.66143E-04 | 5.48408E-05 |
| 6 | 0 | 1.31783E-02 | 2.13002E-02 | -2.0033E-02 | 1.21411E-02 | -3.19024E-03 | 3.3904E-04 |
| 10 | 0 | 1.16057E-02 | -1.17378E-02 | -5.07309E-03 | 4.73064E-03 | -8.45829E-05 | -3.73174E-04 |
| 11 | -0.62331 | 2.18008E-01 | -2.11743E-01 | 7.27627E-02 | -1.31281E-03 | 1.65751E-03 | -3.59862E-03 |
| 12 | -11.3772 | -6.70142E-02 | 5.01093E-02 | -1.52055E-02 | 2.03886E-03 | 1.64055E-04 | -3.72385E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.913 | mm | 0.00365 | printed | table 4 in text.md |
| f_element1 | focal length of element 1 in air |  | -4.941 | mm | 0.0395 | printed | table 4 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.682 | mm | 0.0215 | printed | table 4 in text.md |
| f_element3 | focal length of element 3 in air |  | 4.07 | mm | 0.0326 | printed | table 4 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.509 | mm | 0.0121 | printed | table 4 in text.md |
| f_element6 | focal length of element 6 in air |  | 1.68 | mm | 0.0134 | printed | table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints no index for the filter and the cover. As printed the light focuses 0.239 mm in
  front of the image plane. With glass of index 1.517 there it focuses 0.0698 mm behind the last
  surface; the table prints 0.07 mm.
- The light comes from more than 90 degrees to the axis at the edge of the field. Rays were traced
  up to 80 degrees: with that glass the blur is at most 2.1 micrometers.
- The table of the aspheric terms numbers the last three surfaces 11, 12, 13. By their curvatures
  they are the surfaces 10, 11, 12.
- The table was read by an AI from the text of the patent and traced before it was taken.
