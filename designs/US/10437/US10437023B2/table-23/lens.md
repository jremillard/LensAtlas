# Folded telephoto lens for a phone, 3 elements, 10 mm, f/2.8

- lens: US10437023B2/table-23
- source: US10437023B2
- example: Table 23, in text.md
- type: phone camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.8
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: AI

## Description

A folded telephoto lens for a phone by Apple from the patent "Folded lens system with three
refractive lenses". It has 3 elements with 5 aspheric surfaces. The focal length is 10 mm at f/2.8,
with a half field of 14 degrees. A prism bends the light by 90 degrees between the first lens and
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
- Half field: 14 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop |
| 2 | 4.3054 | 0.6229 | 1.513 / 56.6 | asphere |
| 3 | infinity | 2.0641 | 1.755 / 27.6 | plane plate |
| 4 | infinity | 2.0641 | 1.755 / 27.6 | plane plate |
| 5 | infinity | 0.4 | air |  |
| 6 | -13.1995 | 1.1 | 1.651 / 21.5 | asphere |
| 7 | 10.275 | 1.4081 | air | asphere |
| 8 | 2.3481 | 1.31 | 1.545 / 55.9 | asphere |
| 9 | 2.8574 | 3.2429 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 | plane plate |
| 11 | infinity | 0.1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.67061E-04 | -1.2895E-05 | 0 | 0 | 0 | 0 |
| 6 | 0 | -1.31861E-02 | 3.36712E-03 | -2.96525E-04 | -1.78541E-04 | 7.05953E-05 | -8.5677E-06 |
| 7 | 0 | -2.90682E-02 | 7.93268E-03 | -1.72439E-03 | 2.64817E-04 | -2.47809E-05 | 7.05453E-07 |
| 8 | 0 | -2.93473E-02 | -1.09078E-03 | -1.35728E-04 | -8.13319E-05 | 2.8286E-05 | -4.70059E-06 |
| 9 | 0 | -1.30616E-02 | -3.83832E-03 | 2.21086E-04 | 1.42155E-04 | -4.12877E-05 | 3.28441E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
