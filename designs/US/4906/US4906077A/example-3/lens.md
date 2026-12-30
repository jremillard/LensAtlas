# Zoom lens, 7 elements, 36 to 68 mm, f/3.6 to 6.9

- lens: US4906077A/example-3
- source: US4906077A
- example: Example 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.6 to 6.9
- half_field_deg: 30.6 to 17.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system for use in a
compact camera". It has 7 elements and 1 aspheric surface. The focal length is 36 to 68 mm at f/3.6
to 6.9, with a half field of 30.6 to 17.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d13 |
|---|---|---|---|---|---|
| 1 | 36 | 3.6 | 30.6 | 11.69 | 9.71 |
| 2 | 50 | 5.1 | 23.4 | 6.793 | 23.61 |
| 3 | 68 | 6.9 | 17.7 | 3.459 | 41.47 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.184 | 1.76 | 1.73101 / 40.3 | element 1 |
| 2 | 23.029 | 2.291 | air | asphere |
| 3 | -21.745 | 6.246 | 1.76182 / 26.5 | element 2 |
| 4 | -31.355 | 3.565 | air |  |
| 5 | 35.245 | 4.192 | 1.589 / 48.6 | element 3 |
| 6 | -10.236 | 1.535 | 1.80518 / 25.4 | element 4 |
| 7 | -17.986 | d7 | air |  |
| 8 | -41.66 | 3.055 | 1.80518 / 25.4 | element 5 |
| 9 | -16.655 | 2.059 | air |  |
| 10 | -14.658 | 1.35 | 1.834 / 37.2 | element 6 |
| 11 | -41.379 | 2.253 | air |  |
| 12 | -16.246 | 1.4 | 1.834 / 37.2 | element 7 |
| 13 | -54.551 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 2.4426859E-05 | -5.9747061E-08 | 5.811304E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.71 | mm | 0.216 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.61 | mm | 0.3 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.47 | mm | 0.408 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text only says that in zoom lenses of this kind the first lens group includes the
  diaphragm. Behind that group is a guess; the image is sharp over the field with it.
- The index of the second element is printed as "1,76182".
- The table was read by an AI from the text of the patent and traced before it was taken.
