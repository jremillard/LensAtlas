# Camera lens, 4 elements, 100 mm, f/3.5

- lens: US4688903A/embodiment-2
- source: US4688903A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 31.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Wide angle lens". It has 4
elements and 2 aspheric surfaces. The focal length is 100 mm at f/3.5, with a half field of 31.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent also gives a term in r² (A2), which changes the focal length: it counts in all focal
  lengths.

## System

- Object at infinity.
- Stop: not given. Use surface 6. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.528 | 10.9 | 1.6968 / 55.5 | element 1 |
| 2 | 65.794 | 3.53 | air | asphere |
| 3 | -89.479 | 2.35 | 1.567 / 34 | element 2 |
| 4 | 32.412 | 3.85 | air |  |
| 5 | 43.413 | 5 | 1.492 / 55 | element 3 |
| 6 | -51.854 | 20.85 | air |  |
| 7 | -17.04 | 4.62 | 1.567 / 34 | element 4 |
| 8 | -21.063 | 53.72754 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 2 | 0.00642845 | -5.21896E-05 | -1.81529E-07 | 5.42163E-10 | 2.68108E-12 | 3.32138E-15 |
| 8 | -1.02719 | -8.70551E-04 | -1.10836E-05 | -4.78884E-08 | 1.23991E-10 | -3.18671E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths of element 1, of elements 1 to 3 and of element 4 agree with the table
  too.
- The place of the stop is not in the table. Surface 6 is used for drawings and ray traces: there
  the light of the field meets best.
- The table was read by an AI from the text of the patent and traced before it was taken.
