# Wide-angle lens, 6 elements, 0.935 mm, f/1.99

- lens: US12072467B2/embodiment-6
- source: US12072467B2
- example: Embodiment 6, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.935
- f_number: 1.99
- half_field_deg: 110
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by NIDEC SANKYO CORPORATION from the patent "Wide-angle lens". It has 6 elements
and seven aspheric surfaces. The focal length is 0.935 mm at f/1.99, with a half field of 110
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
- Half field: 110 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.261 | 1.508 | 1.871 / 40.5 | element 1 |
| 2 | 2.912 | 1.806 | air |  |
| 3 | -9.235 | 0.6 | 1.544 / 56.4 | element 2, asphere |
| 4 | 1.571 | 1.392 | air | asphere |
| 5 | 32.006 | 0.998 | 1.635 / 24.2 | element 3, asphere |
| 6 | -2.812 | 0.729 | air | asphere |
| 7 | infinity | 0.128 | air | stop |
| 8 | 7.559 | 1.054 | 1.697 / 46.3 | element 4 |
| 9 | -3.165 | 0.079 | air |  |
| 10 | 11.62 | 0.5 | 1.635 / 24.2 | element 5, asphere |
| 11 | 0.936 | 2.065 | 1.544 / 56.4 | element 6, asphere |
| 12 | -2.668 | 0.1 | air | asphere |
| 13 | infinity | 0.3 | air | infrared cut filter |
| 14 | infinity | 0.77 | air |  |
| 15 | infinity | 0.4 | air | cover of the sensor |
| 16 | infinity | 0.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.60907E-02 | -1.37058E-02 | 1.44741E-03 | -6.06201E-05 |
| 4 | -0.109582 | 6.36603E-02 | 3.71655E-02 | 9.93287E-03 | -2.47329E-02 |
| 5 | 0 | -1.39725E-03 | 1.16123E-02 | -4.75614E-03 | -2.29056E-03 |
| 6 | 0 | 6.84029E-03 | 1.40792E-02 | -1.97181E-02 | 8.88177E-03 |
| 10 | 0 | -1.16961E-02 | -1.1641E-02 | 2.16486E-02 | -1.6597E-02 |
| 11 | -0.752255 | 7.04338E-02 | -9.37235E-02 | 7.09619E-02 | -2.888E-02 |
| 12 | -0.343454 | 3.09007E-02 | -1.67752E-02 | 2.19789E-02 | -1.14855E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.935 | mm | 0.00374 | printed | table 7 in text.md |
| f_element1 | focal length of element 1 in air |  | -4.741 | mm | 0.0379 | printed | table 7 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.421 | mm | 0.0194 | printed | table 7 in text.md |
| f_element3 | focal length of element 3 in air |  | 4.116 | mm | 0.0329 | printed | table 7 in text.md |
| f_element4 | focal length of element 4 in air |  | 3.336 | mm | 0.0267 | printed | table 7 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.634 | mm | 0.0131 | printed | table 7 in text.md |
| f_element6 | focal length of element 6 in air |  | 1.597 | mm | 0.0128 | printed | table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints no index for the filter and the cover. As printed the light focuses 0.238 mm in
  front of the image plane. With glass of index 1.517 there it focuses 0.0701 mm behind the last
  surface; the table prints 0.07 mm.
- The light comes from more than 90 degrees to the axis at the edge of the field. Rays were traced
  up to 80 degrees: with that glass the blur is at most 1.5e+02 micrometers.
- The table was read by an AI from the text of the patent and traced before it was taken.
