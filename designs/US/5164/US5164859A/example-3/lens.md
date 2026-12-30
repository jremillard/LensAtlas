# Zoom lens, 9 elements, 28.9 to 68 mm, f/3.5 to 8.2

- lens: US5164859A/example-3
- source: US5164859A
- example: Example 3 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 28.9 to 68
- f_number: 3.5 to 8.2
- half_field_deg: 37.9 to 18
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system for use with a compact
camera having a wide coverage of angles". It has 9 elements and 2 aspheric surfaces. The focal
length is 28.9 to 68 mm at f/3.5 to 8.2, with a half field of 37.9 to 18 degrees. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d11 | d17 |
|---|---|---|---|---|---|
| 1 | 28.9 | 3.5 | 37.9 | 12.84 | 8.55 |
| 2 | 68 | 8.2 | 18 | 3.44 | 52.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 175.046 | 1.2 | 1.73077 / 40.5 | element 1 |
| 2 | 25.922 | 4.04 | air | asphere |
| 3 | -17.007 | 1.1 | 1.83481 / 42.7 | element 2 |
| 4 | -92.259 | 0.5 | air |  |
| 5 | 27.14 | 5.68 | 1.68893 / 31.1 | element 3 |
| 6 | -67.744 | 0.77 | air |  |
| 7 | 17.744 | 4.42 | 1.49782 / 66.8 | element 4 |
| 8 | -11.279 | 1.2 | 1.84666 / 23.8 | element 5 |
| 9 | -17.769 | 0.1 | air |  |
| 10 | -125.499 | 1.5 | 1.73077 / 40.5 | element 6 |
| 11 | -43.767 | d11 | air | asphere |
| 12 | -31.042 | 2.82 | 1.80518 / 25.4 | element 7 |
| 13 | -16.145 | 2.89 | air |  |
| 14 | -13.421 | 1.35 | 1.834 / 37.2 | element 8 |
| 15 | -24.923 | 1.5 | air |  |
| 16 | -14.966 | 1.4 | 1.834 / 37.2 | element 9 |
| 17 | -68.017 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 4.2225508E-05 | 1.7295002E-08 | 8.5028257E-09 |
| 11 | 0 | 5.5112514E-05 | 1.736811E-07 | -2.0407004E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.55 | mm | 0.13 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 52.3 | mm | 0.13 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the diaphragm stands behind the first lens group (surfaces 1 to 11). Its
  distance is not printed.
- The aspheric terms alpha_4, alpha_6 and alpha_8 are of 4th, 6th and 8th order; no conic constant
  is printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
