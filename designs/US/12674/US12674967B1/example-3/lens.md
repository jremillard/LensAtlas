# Wide-angle lens, 6 elements, 2.96 mm, f/2.2

- lens: US12674967B1/example-3
- source: US12674967B1
- example: Example 3, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.96
- f_number: 2.2
- half_field_deg: 86
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by an independent inventor from a patent on compact wide-angle lenses. It has 6
elements and 7 aspheric surfaces. The focal length is 2.96 mm at f/2.2, with a half field of 86
degrees.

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
- Half field: 86 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7495393 | 1.496998 / 81.594687 | element 1 |
| 2 | 1.945331 | 2.132183 | air |  |
| 3 | -7.727977 | 1.268231 | 1.634086 / 23.177698 | element 2, asphere |
| 4 | -6.195947 | 0.05942069 | air | asphere |
| 5 | infinity | 0.08127906 | air |  |
| 6 | 11.15766 | 1.655449 | 1.56907 / 71.306648 | element 3 |
| 7 | -3.259682 | 0.9173111 | air |  |
| 8 | 11.40435 | 0.5438281 | 1.634086 / 23.177698 | element 4, asphere |
| 9 | 2.441461 | 3.104214 | 1.536497 / 55.980688 | element 5, asphere |
| 10 | -5.29392 | 0.1012623 | air | asphere |
| 11 | 22.67589 | 1.129654 | 1.634086 / 23.177698 | element 6, asphere |
| 12 | 6.11309 | 0.5 | air | asphere |
| 13 | infinity | 0.5 | 1.516797 / 64.212351 | filter |
| 14 | infinity | 1.381951 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -2.67E-03 | 8.61E-04 |
| 4 | 0 | 4.646E-03 | 1.147E-03 |
| 8 | 0 | 1.135E-03 | 0 |
| 9 | -0.3250401 | -2.2E-03 | 0 |
| 10 | 0 | 1.852E-03 | 0 |
| 11 | 0 | -1.437E-02 | -1.5E-04 |
| 12 | 0 | -1.559E-02 | 4.1E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.96 | mm | 0.0138 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprint:** the table prints 10 as the r^14 term of surface 9; that would be a step of many
  metres. It is left out, and the image is sharp.
- Printed focal lengths of the groups: front -5.15, middle 3.98, cemented pair 8.92, rear -13.46 mm.
  Image circle 6.76 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
