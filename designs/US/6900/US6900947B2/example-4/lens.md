# Zoom lens, 8 elements, 4.3 to 12.7 mm, f/2.8 to 4.82

- lens: US6900947B2/example-4
- source: US6900947B2
- example: Example 4 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.3 to 12.7
- f_number: 2.8 to 4.82
- half_field_deg: 30.08
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Imaging lens device". It has 8 elements and 2
aspheric surfaces. The focal length is 4.3 to 12.7 mm at f/2.8 to 4.82, with a half field of 30.08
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
| 1 | 4.3 | 2.8 | 30.08 | 12.341 | 3.387 | 1.684 | 1.28891 |
| 2 | 7.4 | 3.5 | not given | 5.133 | 7.171 | 1.633 | 1.287678 |
| 3 | 12.7 | 4.82 | not given | 1.5 | 14.068 | 0.617 | 1.289011 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.37 | 0.8 | 1.8042 / 46.5 | element 1 |
| 2 | 3.853 | 1.381 | air | asphere |
| 3 | 6.112 | 1.676 | 1.84666 / 23.78 | element 2 |
| 4 | 11.173 | d4 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 3.144 | 0.8 | 1.81474 / 37.03 | element 3, asphere |
| 7 | 2.393 | 1.341 | 1.58913 / 61.25 | element 4 |
| 8 | 5.699 | 0.8 | 1.84666 / 23.78 | element 5 |
| 9 | 2.911 | 1.194 | air |  |
| 10 | 6.125 | 1.356 | 1.618 / 63.39 | element 6 |
| 11 | -14.481 | d11 | air |  |
| 12 | 8.013 | 1.222 | 1.618 / 63.39 | element 7 |
| 13 | 31.092 | d13 | air |  |
| 14 | infinity | 1.7 | 1.618 / 64.2 | filter or cover glass, element 8 |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.917984 | 8.9031E-04 | 8.5045E-06 | 5.2996E-07 | -2.844E-09 |
| 6 | -0.0157 | -1.1022E-03 | -4.3928E-05 | -1.4368E-05 | 1.9844E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3 | mm | 0.0324 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 7.4 | mm | 0.0557 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 12.7 | mm | 0.0956 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half field is printed for the short end only, in the table of the condition values.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0025 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
