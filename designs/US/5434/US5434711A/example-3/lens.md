# Zoom lens, 4 elements, 39.18 to 102 mm, f/4 to 8.3

- lens: US5434711A/example-3
- source: US5434711A
- example: Example 3, tables 7 to 9 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.18 to 102
- f_number: 4 to 8.3
- half_field_deg: 29.9 to 12.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 4
elements and 4 aspheric surfaces. The focal length is 39.18 to 102 mm at f/4 to 8.3, with a half
field of 29.9 to 12.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d6 | d8 |
|---|---|---|---|---|---|---|
| 1 | 39.18 | 4 | 29.9 | 4.02 | 19.26 | 9.41 |
| 2 | 70.49 | 6 | 17.3 | 12.31 | 10.96 | 32.09 |
| 3 | 102 | 8.3 | 12.1 | 16.03 | 7.25 | 54.42 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -162.515 | 1.5 | 1.58547 / 29.9 | element 1, asphere |
| 2 | 80.541 | 3.48 | air |  |
| 3 | 17.385 | 4.03 | 1.48749 / 70.2 | element 2 |
| 4 | 130.27 | d4 | air |  |
| 5 | -25.887 | 7 | 1.56907 / 71.3 | element 3, asphere |
| 6 | -12.931 | d6 | air | asphere |
| 7 | -14.393 | 1.5 | 1.72916 / 54.7 | element 4 |
| 8 | -72.937 | d8 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -6.24791E-06 | -2.40622E-08 | 9.44113E-11 |
| 5 | 0 | -1.67365E-04 | -2.80221E-07 | -2.75681E-08 |
| 6 | 0 | -3.48976E-05 | -2.91059E-07 | 1.86744E-09 |
| 8 | 0 | -3.35516E-05 | 8.39274E-08 | -3.19973E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.18 | mm | 0.157 | printed | Example 3, tables 7 to 9 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.41 | mm | 0.23508 | printed | Example 3, tables 7 to 9 in text.md |
| f_2 | focal length | position 2 | 70.49 | mm | 0.282 | printed | Example 3, tables 7 to 9 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 32.09 | mm | 0.42294 | printed | Example 3, tables 7 to 9 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | Example 3, tables 7 to 9 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 54.42 | mm | 0.612 | printed | Example 3, tables 7 to 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not name its place. Surface 5 is taken for drawings: rays traced over the
  whole field are sharpest with it.
- Misprint corrected: the space d6 at the short focal length is printed as 18.26 and taken as 19.26.
  As printed, the focal length would be 41.6 instead of 39.18; with it the focal length and the
  image distance both follow within 0.02 %.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.021 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
