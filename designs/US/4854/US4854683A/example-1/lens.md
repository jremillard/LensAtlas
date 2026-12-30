# Zoom lens, 7 elements, 39.1 to 67.9 mm, f/3.6 to 6.3

- lens: US4854683A/example-1
- source: US4854683A
- example: Example 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 67.9
- f_number: 3.6 to 6.3
- half_field_deg: 28.9 to 17.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens". It has 7 elements and 1 aspheric
surface. The focal length is 39.1 to 67.9 mm at f/3.6 to 6.3, with a half field of 28.9 to 17.95
degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 39.1 | 3.6 | 28.9 | 11.076 | 1.744 | 8.926205 |
| 2 | 51.6 | not given | not given | 5.769 | 17.036 | 8.9178 |
| 3 | 67.9 | 6.3 | 17.95 | 1.741 | 37.178 | 8.895614 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.912 | 2.25 | 1.8503 / 32.2 | element 1 |
| 2 | 61.322 | 0.49 | air |  |
| 3 | -52.203 | 0.8 | 1.68893 / 31.2 | element 2 |
| 4 | 12.892 | 5.33 | air |  |
| 5 | 38.345 | 0.75 | 1.80518 / 25.5 | element 3 |
| 6 | 20.457 | 2.65 | 1.713 / 53.9 | element 4 |
| 7 | -22.642 | d7 | air |  |
| 8 | -41.015 | 3.4 | 1.57501 / 41.5 | element 5 |
| 9 | -16.623 | 2.67 | air |  |
| 10 | -14.207 | 1.3 | 1.713 / 53.9 | element 6 |
| 11 | 203.398 | d11 | air |  |
| 12 | 2934.35 | 6.2 | 1.491 / 61.4 | element 7, asphere |
| 13 | -44.834 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 8716.3432 | -5.02205E-06 | 2.24529E-08 | -4.92577E-11 | 4.10291E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 51.6 | mm | 0.206 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not name its place. Surface 5 is taken for drawings: rays traced over the
  whole field are sharpest with it.
- The conic constant is taken as printed. The picture tells little about it; a value one smaller
  changes nothing visible.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0087 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
