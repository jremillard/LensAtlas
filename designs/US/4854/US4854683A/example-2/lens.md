# Zoom lens, 7 elements, 40 to 63 mm, f/3.6 to 5.7

- lens: US4854683A/example-2
- source: US4854683A
- example: Example 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40 to 63
- f_number: 3.6 to 5.7
- half_field_deg: 28.5 to 19.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens". It has 7 elements and 1 aspheric
surface. The focal length is 40 to 63 mm at f/3.6 to 5.7, with a half field of 28.5 to 19.25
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
| 1 | 40 | 3.6 | 28.5 | 12.163 | 1.282 | 9.467823 |
| 2 | 50.2 | not given | not given | 5.552 | 16.317 | 9.480715 |
| 3 | 63 | 5.7 | 19.25 | 0.284 | 35.185 | 9.503998 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.564 | 2.3 | 1.834 / 37.3 | element 1 |
| 2 | 42.333 | 1.3 | air |  |
| 3 | -69.136 | 0.8 | 1.64769 / 33.8 | element 2 |
| 4 | 12.178 | 4.86 | air |  |
| 5 | 28.321 | 0.8 | 1.72825 / 28.3 | element 3 |
| 6 | 17.515 | 2.7 | 1.62041 / 60.3 | element 4 |
| 7 | -23.841 | d7 | air |  |
| 8 | -43.618 | 3.6 | 1.56732 / 42.8 | element 5 |
| 9 | -16.194 | 2.19 | air |  |
| 10 | -13.889 | 1.3 | 1.62041 / 60.3 | element 6 |
| 11 | 285.902 | d11 | air |  |
| 12 | 3576.68 | 5.4 | 1.491 / 61.4 | element 7 |
| 13 | -50.263 | d13 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -4.53522 | 2.28436E-06 | -4.82469E-08 | 1.41316E-10 | -1.38128E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 50.2 | mm | 0.201 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 63 | mm | 0.252 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not name its place. Surface 5 is taken for drawings: rays traced over the
  whole field are sharpest with it.
- The conic constant is taken as printed. The picture tells little about it; a value one smaller
  changes nothing visible.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0053 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
