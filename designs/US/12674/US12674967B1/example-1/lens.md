# Wide-angle lens, 6 elements, 4.62 mm, f/2.8

- lens: US12674967B1/example-1
- source: US12674967B1
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.62
- f_number: 2.8
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by an independent inventor from a patent on compact wide-angle lenses. It has 6
elements and 7 aspheric surfaces. The focal length is 4.62 mm at f/2.8, with a half field of 45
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
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.97875 | 0.9998302 | 1.456498 / 90.47088 | element 1 |
| 2 | 3.08173 | 3.064114 | air |  |
| 3 | -12.3987 | 2.493347 | 1.634086 / 23.1777 | element 2, asphere |
| 4 | -11.0328 | 0.4858577 | air | asphere |
| 5 | 19.05046 | 2.709181 | 1.5928 / 68.3459 | element 3 |
| 6 | -5.54487 | 1.226372 | air |  |
| 7 | 18.54943 | 1.363663 | 1.634086 / 23.1777 | element 4, asphere |
| 8 | 3.499651 | 4.075564 | 1.536497 / 55.98069 | element 5, asphere |
| 9 | -10.371 | 0.5053372 | air | asphere |
| 10 | 8.62692 | 1.886065 | 1.634086 / 23.1777 | element 6, asphere |
| 11 | 5.52849 | 0.81625 | air | asphere |
| 12 | infinity | 0.5 | 1.516797 / 64.21235 | filter |
| 13 | infinity | 1.876691 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 5.52E-04 | 8.75E-05 | 0 |
| 4 | 0 | 2.245E-03 | 8.15E-05 | 0 |
| 7 | 0 | 9.2E-04 | 0 | 0 |
| 8 | -0.378464 | 0 | 0 | 0 |
| 9 | 0 | 7.1E-04 | 1.12E-04 | 0 |
| 10 | 0 | -3.65E-03 | 1.15E-04 | 0 |
| 11 | 0 | -4.95E-03 | 1.13E-04 | -6.91E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.62 | mm | 0.0185 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed focal lengths of the groups: front -9.13, middle 6.43, cemented pair 17.86, rear -31.58
  mm. Image circle 7.29 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
