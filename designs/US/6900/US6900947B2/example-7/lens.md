# Zoom lens, 8 elements, 3.7 to 11.1 mm, f/2.8 to 4.75

- lens: US6900947B2/example-7
- source: US6900947B2
- example: Example 7 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.7 to 11.1
- f_number: 2.8 to 4.75
- half_field_deg: 34.08
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Imaging lens device". It has 8 elements and 2
aspheric surfaces. The focal length is 3.7 to 11.1 mm at f/2.8 to 4.75, with a half field of 34.08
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
| 1 | 3.7 | 2.8 | 34.08 | 11.856 | 4.396 | 0.695 | 1.213118 |
| 2 | 6.4 | 3.46 | not given | 5.036 | 7.331 | 0.958 | 1.208347 |
| 3 | 11.1 | 4.75 | not given | 1.5 | 13.34 | 0.528 | 1.18415 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.994 | 0.8 | 1.8042 / 46.5 | element 1 |
| 2 | 3.472 | 1.546 | air | asphere |
| 3 | 5.85 | 1.626 | 1.84666 / 23.78 | element 2 |
| 4 | 10.302 | d4 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 5.145 | 1.264 | 1.8042 / 46.5 | element 3, asphere |
| 7 | -10.464 | 1.169 | 1.48749 / 70.44 | element 4 |
| 8 | -7.576 | 0.8 | 1.7552 / 27.53 | element 5 |
| 9 | 4.564 | 0.541 | air |  |
| 10 | 18.2 | 1.063 | 1.8042 / 46.5 | element 6 |
| 11 | -10.526 | d11 | air |  |
| 12 | 8.998 | 1.244 | 1.618 / 63.39 | element 7 |
| 13 | 129.377 | d13 | air |  |
| 14 | infinity | 1.7 | 1.5168 / 64.2 | filter or cover glass, element 8 |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.74797 | 7.0604E-04 | 1.279E-05 | 7.4823E-07 | -2.6178E-08 |
| 6 | 0.1462 | -8.0387E-04 | 6.3344E-06 | -1.1753E-05 | 1.5469E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.7 | mm | 0.0148 | printed | Example 7 in text.md |
| f_2 | focal length | position 2 | 6.4 | mm | 0.0256 | printed | Example 7 in text.md |
| f_3 | focal length | position 3 | 11.1 | mm | 0.0444 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half field is printed for the short end only, in the table of the condition values.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0016 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
