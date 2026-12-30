# Camera lens, 3 elements, 30.68 mm, f/8

- lens: US5412510A/table-5
- source: US5412510A
- example: Table 5, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 30.68
- f_number: 8
- half_field_deg: not given
- magnification: -0.112
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Imaging optical system for
compensating change of temperature". It has 3 elements and 1 aspheric surface. The focal length is
30.68 mm at f/8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 297.447 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.121 | 6 | 1.49186 / 57.4 | element 1, asphere |
| 2 | 500 | 2.37 | air |  |
| 3 | -10.682 | 1.4 | 1.58547 / 29.9 | element 2 |
| 4 | 17.011 | 1.51 | air |  |
| 5 | 52.13 | 2.36 | 1.804 / 46.6 | element 3 |
| 6 | -13.719 | 27.59 | air |  |
| 7 | infinity | 0.7 | 1.51633 / 64.1 |  |
| 8 | infinity | 0.01695422 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | 0.424337 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.68 | mm | 0.123 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- Example 2 of the second embodiment. The magnification -0.112 is printed; the object distance is
  calculated from it, and the image then falls on the rear face of the cover glass, within 0.02 mm.
- The formula of the asphere is only in the page image. K is taken as the usual conic constant: rays
  from the axis then meet within 2.6 micrometers (rms), against 4.7 if K were 1 + K.
- The focal length is printed for the e line (546 nm), the indices are for the d line.
