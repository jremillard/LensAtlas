# Folded telephoto lens for a phone, 4 elements, 12 mm, f/2.6

- lens: US10234659B2/table-14
- source: US10234659B2
- example: Table 14, in text.md
- type: phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- f_number: 2.6
- half_field_deg: 11.85
- wavelength_um: 0.5876
- reading: AI

## Description

A folded telephoto lens for a phone by Apple from the patent "Folded lens system with four
refractive lenses". It has 4 elements with 7 aspheric surfaces. The focal length is 12 mm at f/2.6,
with a half field of 11.85 degrees. A prism bends the light by 90 degrees between the first lens and
the others. The path is drawn straight here.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5376 | air | stop |
| 2 | 4.989 | 0.824 | 1.513 / 56.6 | asphere |
| 3 | infinity | 2.502 | 1.755 / 27.6 | plane plate |
| 4 | infinity | 2.502 | 1.755 / 27.6 | plane plate |
| 5 | infinity | 0.05 | air |  |
| 6 | 5.994 | 0.598 | 1.651 / 21.5 | asphere |
| 7 | 3.015 | 2.0714 | air | asphere |
| 8 | 3.2 | 1.567 | 1.545 / 55.9 | asphere |
| 9 | 4.304 | 1.06 | air | asphere |
| 10 | 5.66 | 0.699 | 1.545 / 55.9 | asphere |
| 11 | 4.291 | 2.32 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 | plane plate |
| 13 | infinity | 0.1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -6.582527E-05 | 2.046512E-06 | 0 | 0 | 0 | 0 |
| 6 | 0 | -2.037533E-02 | 1.110012E-03 | 0 | 0 | 0 | 0 |
| 7 | 0 | -2.884337E-02 | 1.366167E-03 | -3.673243E-05 | -2.27383E-06 | 0 | 0 |
| 8 | 0 | -1.642463E-03 | -1.48082E-04 | -7.238769E-05 | 1.946842E-06 | 0 | 0 |
| 9 | 0 | -3.926273E-03 | 2.248217E-03 | -6.422383E-04 | 8.971135E-05 | -1.268152E-05 | 1.218277E-06 |
| 10 | 0 | -4.679289E-02 | 3.481463E-03 | -2.305817E-04 | 1.991886E-05 | 1.788224E-06 | 0 |
| 11 | 0 | -4.674529E-02 | 5.658225E-03 | -6.688362E-04 | 7.402455E-05 | -3.598719E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.048 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
