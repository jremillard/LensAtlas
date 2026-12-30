# Camera lens, 4 elements, 100 mm, f/4

- lens: US4443069A/embodiment-5
- source: US4443069A
- example: Embodiment 5 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Compact camera lens system with a short
overall length". It has 4 elements and 2 aspheric surfaces. The focal length is 100 mm at f/4, with
a half field of 31.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent names the terms of surface 7 A₇, B₇, C₇, D₇ and those of surface 8 A₈, B₈, C₈, D₈:
  these are A4, A6, A8 and A10.

## System

- Object at infinity.
- Stop: not given. Use surface 6. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.1306 | 8.5401 | 1.72916 / 54.68 | element 1 |
| 2 | 61.089 | 2.2857 | air |  |
| 3 | -253.2396 | 6.4866 | 1.84666 / 23.88 | element 2 |
| 4 | 54.3144 | 3.2002 | air |  |
| 5 | 54.1881 | 11.8266 | 1.6668 / 33.04 | element 3 |
| 6 | -110.136 | 15.0908 | air |  |
| 7 | -19.2806 | 4.6697 | 1.53256 / 45.91 | element 4, asphere |
| 8 | -32.4575 | 45.80775 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -2.423E-05 | -2.6146E-08 | -3.1231E-11 | -1.339E-12 |
| 8 | 0 | -1.5141E-05 | 2.2694E-09 | -4.2686E-11 | 2.142E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths of elements 1 to 3 and of element 4 and the telephoto ratio agree with
  the table too.
- The place of the stop is not in the table. Surface 6 is used for drawings and ray traces: there
  the light of the field meets best.
- The table was read by an AI from the text of the patent and traced before it was taken.
