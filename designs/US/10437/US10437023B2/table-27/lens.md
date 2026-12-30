# Folded telephoto lens for a phone, 3 elements, 16 mm, f/3.8

- lens: US10437023B2/table-27
- source: US10437023B2
- example: Table 27, in text.md
- type: phone camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16
- f_number: 3.8
- half_field_deg: 8.9
- wavelength_um: 0.5876
- reading: AI

## Description

A folded telephoto lens for a phone by Apple from the patent "Folded lens system with three
refractive lenses". It has 3 elements with 4 aspheric surfaces. The focal length is 16 mm at f/3.8,
with a half field of 8.9 degrees. A prism bends the light by 90 degrees between the first lens and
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
- Half field: 8.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3655 | air | stop |
| 2 | 5.5666 | 0.6155 | 1.513 / 56.6 | asphere |
| 3 | infinity | 2.4773 | 1.755 / 27.6 | plane plate |
| 4 | infinity | 2.4773 | 1.755 / 27.6 | plane plate |
| 5 | infinity | 0.4 | air |  |
| 6 | -9.4597 | 1.1 | 1.651 / 21.5 | asphere |
| 7 | -57.2358 | 5.0141 | air |  |
| 8 | 3.6676 | 1.31 | 1.545 / 55.9 | asphere |
| 9 | 3.2803 | 4.143 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 | plane plate |
| 11 | infinity | 0.1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -7.3955E-07 | 1.21192E-05 | 0 | 0 | 0 | 0 |
| 6 | 0 | -1.88716E-04 | -4.2411E-05 | -2.3665E-06 | 0 | 0 | 0 |
| 8 | 0 | -4.69962E-03 | -9.74285E-04 | 3.07164E-04 | -9.15076E-05 | 1.25986E-05 | -6.90588E-07 |
| 9 | 0 | -5.45999E-03 | -1.50061E-03 | 4.57976E-04 | -1.4692E-04 | 2.23759E-05 | -1.34154E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16 | mm | 0.064 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints A14 of surface 6 as 8.56770E-06, the very number of Table 24, which has one term
  more. Without this term the picture is sharp, with it it is blurred ten times. It is left out as a
  leftover of the other table.
- The table was read by an AI from the text of the patent and traced before it was taken.
