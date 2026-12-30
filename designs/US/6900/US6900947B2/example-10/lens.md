# Zoom lens, 8 elements, 3.7 to 11.1 mm, f/2.8 to 4.62

- lens: US6900947B2/example-10
- source: US6900947B2
- example: Example 10 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.7 to 11.1
- f_number: 2.8 to 4.62
- half_field_deg: 33.98
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Imaging lens device". It has 8 elements and 3
aspheric surfaces. The focal length is 3.7 to 11.1 mm at f/2.8 to 4.62, with a half field of 33.98
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 3.7 | 2.8 | 33.98 | 14.689 | 3.271 | 0.7202458 |
| 2 | 6.4 | 3.33 | not given | 4.95 | 4.536 | 1.743775 |
| 3 | 11.1 | 4.62 | not given | 0.714 | 9.744 | 1.684561 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.41 | 0.6 | 1.77377 / 47.17 | element 1 |
| 2 | 4.632 | 2.76 | air | asphere |
| 3 | 8.453 | 1.18 | 1.84666 / 23.78 | element 2 |
| 4 | 13.342 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 7.302 | 1.5 | 1.58913 / 61.25 | element 3, asphere |
| 7 | -11.987 | 0.1 | air |  |
| 8 | 3.463 | 1.162 | 1.48749 / 70.44 | element 4 |
| 9 | 7.545 | 0.6 | 1.62588 / 35.74 | element 5 |
| 10 | 6.356 | 0.6 | 1.84666 / 23.78 | element 6 |
| 11 | 2.584 | d11 | air |  |
| 12 | 7.28 | 1.538 | 1.48749 / 70.44 | element 7, asphere |
| 13 | -27.93 | 0.6 | air |  |
| 14 | infinity | 1.7 | 1.5168 / 64.2 | filter or cover glass, element 8 |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.957842 | 4.564E-04 | 3.7721E-05 | -2.7034E-06 | 1.2077E-07 | -2.0555E-09 |
| 6 | 2.9934 | -1.7251E-03 | -5.214E-05 | -5.525E-06 | 8.1274E-07 | -6.5613E-08 |
| 12 | -0.79607 | -1.8824E-04 | 1.5999E-05 | 1.0173E-05 | -1.3747E-06 | 5.5848E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.7 | mm | 0.0148 | printed | Example 10 in text.md |
| f_2 | focal length | position 2 | 6.4 | mm | 0.0256 | printed | Example 10 in text.md |
| f_3 | focal length | position 3 | 11.1 | mm | 0.0444 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half field is printed for the short end only, in the table of the condition values.
- Radius 4 is printed as 3.342. It is taken as 13.342: only so do the three focal lengths follow,
  within 0.14 %.
- The space 13 is printed as one number, 0.600, though the last lens group moves in the similar
  examples. With it the image wanders by 1 mm over the zoom range; the focal lengths do not depend
  on it.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0011 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
