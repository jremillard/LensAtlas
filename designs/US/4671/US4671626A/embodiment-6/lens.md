# Camera lens, 5 elements, 100 mm, f/1.73

- lens: US4671626A/embodiment-6
- source: US4671626A
- example: Embodiment 6 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.73
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Photographic lens system". It has
5 elements and 1 aspheric surface. The focal length is 100 mm at f/1.73, with a half field of 23
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.693 | 10.6 | 1.6968 / 56.47 | element 1 |
| 2 | 224.045 | 0.31 | air |  |
| 3 | 45.996 | 7.2 | 1.5916 / 30.9 | element 2, asphere |
| 4 | 30.848 | 18.14 | air |  |
| 5 | -42.4 | 3.5 | 1.75 / 25.14 | element 3 |
| 6 | 307.634 | 5 | air |  |
| 7 | -86.107 | 5.7 | 1.805 / 40.97 | element 4 |
| 8 | -48.073 | 0.31 | air |  |
| 9 | 164.729 | 7.8 | 1.7885 / 45.68 | element 5 |
| 10 | -90.608 | 71.9272 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -4.3571988E-07 | 1.2310331E-09 | -5.2687221E-12 | 7.9396053E-15 | -4.078642E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the index of element 2 is printed as 1.5196 and taken as 1.5916, two digits
  exchanged. It is the glass with Abbe number 30.90 of the other embodiments, and only with it does
  the focal length follow (97.4 mm as printed).
- The table was read by an AI from the text of the patent and traced before it was taken.
