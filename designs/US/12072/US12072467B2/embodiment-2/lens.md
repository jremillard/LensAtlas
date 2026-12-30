# Wide-angle lens, 6 elements, 0.922 mm, f/2

- lens: US12072467B2/embodiment-2
- source: US12072467B2
- example: Embodiment 2, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.922
- f_number: 2
- half_field_deg: 110
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by NIDEC SANKYO CORPORATION from the patent "Wide-angle lens". It has 6 elements
and seven aspheric surfaces. The focal length is 0.922 mm at f/2, with a half field of 110 degrees.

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
| 1 | 12.334 | 1.6 | 1.871 / 40.5 | element 1 |
| 2 | 3.015 | 1.761 | air |  |
| 3 | 24.015 | 0.6 | 1.544 / 56.4 | element 2, asphere |
| 4 | 1.179 | 1.393 | air | asphere |
| 5 | 15.226 | 1 | 1.635 / 24.2 | element 3, asphere |
| 6 | -2.785 | 0.701 | air | asphere |
| 7 | infinity | 0.069 | air | stop |
| 8 | 9.337 | 1.1 | 1.804 / 46.3 | element 4 |
| 9 | -2.876 | 0.069 | air |  |
| 10 | -26.312 | 0.5 | 1.635 / 24.2 | element 5, asphere |
| 11 | 0.902 | 2.069 | 1.544 / 56.4 | element 6, asphere |
| 12 | -2.072 | 0.1 | air | asphere |
| 13 | infinity | 0.3 | air | infrared cut filter |
| 14 | infinity | 0.77 | air |  |
| 15 | infinity | 0.4 | air | cover of the sensor |
| 16 | infinity | 0.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 8.37813E-03 | -1.82784E-03 | -1.10854E-06 | 2.01334E-05 |
| 4 | -1 | 4.91542E-02 | 4.48973E-03 | 1.36797E-02 | -6.13036E-03 |
| 5 | 0 | -1.2515E-02 | 4.84745E-03 | 1.01819E-03 | -7.38322E-04 |
| 6 | 0 | 3.95372E-03 | 3.77368E-03 | -1.95869E-03 | -8.02568E-05 |
| 10 | 0 | -2.55829E-02 | 3.22804E-04 | 1.14547E-02 | -2.00567E-02 |
| 11 | -1 | 6.59667E-02 | -4.03808E-02 | -7.94757E-03 | 1.77867E-02 |
| 12 | -1 | 3.2809E-02 | -2.02601E-02 | 1.81129E-02 | -6.95727E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.922 | mm | 0.00369 | printed | table 3 in text.md |
| f_element1 | focal length of element 1 in air |  | -4.981 | mm | 0.0398 | printed | table 3 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.301 | mm | 0.0184 | printed | table 3 in text.md |
| f_element3 | focal length of element 3 in air |  | 3.79 | mm | 0.0303 | printed | table 3 in text.md |
| f_element4 | focal length of element 4 in air |  | 2.848 | mm | 0.0228 | printed | table 3 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.364 | mm | 0.0109 | printed | table 3 in text.md |
| f_element6 | focal length of element 6 in air |  | 1.531 | mm | 0.0122 | printed | table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints no index for the filter and the cover. As printed the light focuses 0.239 mm in
  front of the image plane. With glass of index 1.517 there it focuses 0.0695 mm behind the last
  surface; the table prints 0.07 mm.
- The light comes from more than 90 degrees to the axis at the edge of the field. Rays were traced
  up to 80 degrees: with that glass the blur is at most 2.2e+02 micrometers.
- The table was read by an AI from the text of the patent and traced before it was taken.
