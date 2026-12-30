# Wide-angle lens, 6 elements, 0.912 mm, f/2.03

- lens: US12072467B2/embodiment-1
- source: US12072467B2
- example: Embodiment 1, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.912
- f_number: 2.03
- half_field_deg: 110
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by NIDEC SANKYO CORPORATION from the patent "Wide-angle lens". It has 6 elements
and seven aspheric surfaces. The focal length is 0.912 mm at f/2.03, with a half field of 110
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
| 1 | 12.734 | 1.619 | 1.87 / 40.5 | element 1 |
| 2 | 2.909 | 1.821 | air |  |
| 3 | 157.059 | 0.598 | 1.55 / 56.4 | element 2, asphere |
| 4 | 1.229 | 1.374 | air | asphere |
| 5 | 9.03 | 0.995 | 1.642 / 24.2 | element 3, asphere |
| 6 | -2.763 | 0.669 | air | asphere |
| 7 | infinity | 0.069 | air | stop |
| 8 | 11.765 | 1.05 | 1.804 / 46.3 | element 4 |
| 9 | -2.849 | 0.06 | air |  |
| 10 | -24.949 | 0.498 | 1.642 / 24.2 | element 5, asphere |
| 11 | 0.863 | 2.073 | 1.55 / 56.4 | element 6, asphere |
| 12 | -2.077 | 0.1 | air | asphere |
| 13 | infinity | 0.3 | air | infrared cut filter |
| 14 | infinity | 0.768 | air |  |
| 15 | infinity | 0.4 | air | cover of the sensor |
| 16 | infinity | 0.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.85968E-02 | -3.23942E-03 | -1.12025E-04 | 5.5954E-05 |
| 4 | -1 | 5.18753E-02 | 1.46973E-02 | 1.92409E-02 | -1.23604E-02 |
| 5 | 0 | -1.88525E-02 | 1.74278E-02 | -9.25972E-03 | 4.35823E-03 |
| 6 | 0 | 2.0205E-03 | 7.7687E-03 | -2.99549E-03 | -1.71495E-03 |
| 10 | 0 | -1.87608E-02 | -1.94575E-02 | 3.94528E-02 | -4.84194E-02 |
| 11 | -1 | 9.50681E-02 | -7.25104E-02 | 2.06821E-03 | 1.77497E-02 |
| 12 | -1 | 3.83919E-02 | -2.86114E-02 | 2.17271E-02 | -7.47041E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.912 | mm | 0.00365 | printed | table 1 in text.md |
| f_element1 | focal length of element 1 in air |  | -4.69 | mm | 0.0375 | printed | table 1 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.254 | mm | 0.018 | printed | table 1 in text.md |
| f_element3 | focal length of element 3 in air |  | 3.409 | mm | 0.0273 | printed | table 1 in text.md |
| f_element4 | focal length of element 4 in air |  | 2.947 | mm | 0.0236 | printed | table 1 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.289 | mm | 0.0103 | printed | table 1 in text.md |
| f_element6 | focal length of element 6 in air |  | 1.478 | mm | 0.0118 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints no index for the filter and the cover. As printed the light focuses 0.242 mm in
  front of the image plane. With glass of index 1.517 there it focuses 0.0662 mm behind the last
  surface; the table prints 0.07 mm.
- The light comes from more than 90 degrees to the axis at the edge of the field. Rays were traced
  up to 80 degrees: with that glass the blur is at most 2.4e+02 micrometers.
- The table was read by an AI from the text of the patent and traced before it was taken.
