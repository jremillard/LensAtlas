# Zoom lens, 8 elements, 3.7 to 11.1 mm, f/2.8 to 4.64

- lens: US6900947B2/example-9
- source: US6900947B2
- example: Example 9 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.7 to 11.1
- f_number: 2.8 to 4.64
- half_field_deg: 34.02
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Imaging lens device". It has 8 elements and 3
aspheric surfaces. The focal length is 3.7 to 11.1 mm at f/2.8 to 4.64, with a half field of 34.02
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

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 3.7 | 2.8 | 34.02 | 14.749 | 2.521 | 0.603 | 0.7047918 |
| 2 | 6.4 | 3.32 | not given | 4.896 | 3.664 | 1.372 | 0.7068335 |
| 3 | 11.1 | 4.64 | not given | 0.714 | 8.419 | 0.6 | 0.679724 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.845 | 1 | 1.77377 / 47.17 | element 1 |
| 2 | 4.532 | 2.285 | air | asphere |
| 3 | 7.397 | 1.602 | 1.84666 / 23.78 | element 2 |
| 4 | 11.705 | d4 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 8.07 | 1.716 | 1.58913 / 61.25 | element 3, asphere |
| 7 | -6.828 | 0.1 | air |  |
| 8 | 33.916 | 0.6 | 1.84666 / 23.78 | element 4 |
| 9 | 10.422 | 1.407 | 1.8042 / 46.5 | element 5 |
| 10 | -3.231 | 1.717 | 1.59551 / 39.22 | element 6 |
| 11 | 3.154 | d11 | air |  |
| 12 | 7.784 | 1.2 | 1.48749 / 70.44 | element 7, asphere |
| 13 | -32.962 | d13 | air |  |
| 14 | infinity | 1.7 | 1.5168 / 64.2 | filter or cover glass, element 8 |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.057547 | 7.3212E-04 | 4.0379E-05 | -3.0424E-06 | 1.5307E-07 | -2.7398E-09 |
| 6 | -3.3793 | -2.6006E-03 | -1.3413E-04 | -7.8171E-06 | 7.6194E-06 | -1.8804E-06 |
| 12 | -3.904 | 6.7481E-04 | 1.2901E-04 | -1.9512E-05 | 1.8944E-06 | -7.4522E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.7 | mm | 0.0148 | printed | Example 9 in text.md |
| f_2 | focal length | position 2 | 6.4 | mm | 0.0256 | printed | Example 9 in text.md |
| f_3 | focal length | position 3 | 11.1 | mm | 0.0444 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half field is printed for the short end only, in the table of the condition values.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0007 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
