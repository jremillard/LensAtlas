# Camera lens, 5 elements, 100 mm, f/4

- lens: US4767201A/embodiment-24
- source: US4767201A
- example: Embodiment 24 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 35.1
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Wide angle lens". It has 5
elements and 3 aspheric surfaces. The focal length is 100 mm at f/4, with a half field of 35.1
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
- Half field: 35.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.161 | 8.33 | 1.62041 / 60.3 | element 1 |
| 2 | 55.286 | 3.23 | air |  |
| 3 | -72.62 | 1.67 | 1.84666 / 23.9 | element 2 |
| 4 | 48.792 | 0.81 | air |  |
| 5 | 56.205 | 2.67 | 1.492 / 55 | element 3 |
| 6 | 102.794 | 0.33 | air | asphere |
| 7 | 60.098 | 6.17 | 1.69895 / 30.1 | element 4 |
| 8 | -50.252 | 21.84 | air |  |
| 9 | -16.068 | 2.67 | 1.492 / 55 | element 5, asphere |
| 10 | -22.965 | 46.3 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 6 | 0.0466658 | 9.94571E-04 | 3.90452E-06 | 2.85712E-08 | -1.57715E-10 | 2.47038E-12 | 8.06277E-14 | 1.45368E-15 | 2.14475E-17 |
| 9 | 0.00137436 | -4.31652E-06 | 8.26933E-10 | 1.23673E-11 | 2.13704E-13 | 3.51398E-15 | 5.25111E-17 | 0 | 9.19426E-21 |
| 10 | 0.0969262 | 2.57038E-03 | 5.02112E-07 | 2.69935E-08 | -4.21703E-10 | -7.62587E-12 | -1.41752E-12 | 0 | -6.48079E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 24 in text.md |
| bf | paraxial focus from the last surface |  | 46.3 | mm | 0.6 | printed | Embodiment 24 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms have the powers 2 and up, also odd ones, as printed. The term of power 2
  changes the focal length.
- The patent prints how far each aspheric surface departs from a sphere at a given height. These
  values follow from the terms to 1 percent, which confirms the terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
