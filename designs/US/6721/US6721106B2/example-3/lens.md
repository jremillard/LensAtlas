# Zoom lens, 11 elements, 4.45 to 12.7 mm, f/2.7 to 2.89

- lens: US6721106B2/example-3
- source: US6721106B2
- example: Example 3 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.45 to 12.7
- f_number: 2.7 to 2.89
- half_field_deg: 38.3 to 14.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 11 elements and 5
aspheric surfaces. The focal length is 4.45 to 12.7 mm at f/2.7 to 2.89, with a half field of 38.3
to 14.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d17 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.45 | 2.7 | 38.3 | 1.5 | 10.824 | 1.112 | 2.53 | 1.198689 |
| 2 | 7.8 | 2.84 | 23.2 | 3.907 | 3.774 | 7.313 | 0.971 | 1.19825 |
| 3 | 12.7 | 2.89 | 14.55 | 1.412 | 1 | 12.854 | 0.7 | 1.196582 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.274 | 1 | 1.7433 / 49.22 | element 1 |
| 2 | 5.143 | 3.5 | air |  |
| 3 | 302.871 | 1.8 | 1.522 / 52.2 | element 2, asphere |
| 4 | -39.78 | d4 | air | asphere |
| 5 | -20 | 0.8 | 1.63854 / 55.45 | element 3 |
| 6 | 10.669 | 0.8 | air |  |
| 7 | 12.45 | 1.55 | 1.84666 / 23.78 | element 4 |
| 8 | 48.662 | d8 | air |  |
| 9 | infinity | 0.6 | air | stop |
| 10 | 11.059 | 1.807 | 1.7725 / 49.77 | element 5 |
| 11 | 137.002 | 0.1 | air |  |
| 12 | 7.339 | 2.8 | 1.7545 / 51.57 | element 6 |
| 13 | -37.431 | 0.01 | 1.514 / 42.83 | element 7 |
| 14 | -37.431 | 0.712 | 1.84666 / 23.78 | element 8 |
| 15 | 6.744 | 1.282 | air |  |
| 16 | 9.773 | 1.5 | 1.522 / 52.2 | element 9 |
| 17 | 33.228 | d17 | air | asphere |
| 18 | 22.508 | 1 | 1.5834 / 30.23 | element 10, asphere |
| 19 | 8.706 | 0.773 | air | asphere |
| 20 | 53.706 | 1.801 | 1.7859 / 43.93 | element 11 |
| 21 | -10.576 | d21 | air |  |
| 22 | infinity | 2 | 1.5168 / 64.2 | filter |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 2.8635E-04 | 1.5667E-05 | -5.7168E-07 |
| 4 | 0 | -1.7053E-04 | 8.0129E-06 | -9.4476E-07 |
| 17 | 0 | 1.4359E-03 | 1.9756E-05 | 2.432E-06 |
| 18 | 0 | -1.4772E-03 | -2.823E-05 | 3.9925E-06 |
| 19 | 0 | -1.2532E-03 | -1.5384E-05 | 2.8984E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.45 | mm | 0.0178 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 7.8 | mm | 0.0312 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 12.7 | mm | 0.0508 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
