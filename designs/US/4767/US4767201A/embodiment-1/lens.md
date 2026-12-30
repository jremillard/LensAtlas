# Camera lens, 4 elements, 100 mm, f/4

- lens: US4767201A/embodiment-1
- source: US4767201A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Wide angle lens". It has 4
elements and 2 aspheric surfaces. The focal length is 100 mm at f/4, with a half field of 35.6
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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.826 | 9.33 | 1.6228 / 57 | element 1, asphere |
| 2 | 111.88 | 3.33 | air |  |
| 3 | -95.275 | 2.67 | 1.84666 / 23.9 | element 2 |
| 4 | 45.833 | 3 | air |  |
| 5 | 54.366 | 5.67 | 1.5927 / 35.3 | element 3 |
| 6 | -50.903 | 22.74 | air |  |
| 7 | -14.991 | 3.33 | 1.6968 / 55.5 | element 4 |
| 8 | -18.93 | 42.62 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.65277E-04 | -2.42299E-07 | 4.24465E-10 | -7.61811E-10 | -2.55577E-11 | -5.76347E-13 | -1.10042E-14 | -1.92674E-16 |
| 8 | 0 | 2.50649E-03 | -6.34509E-06 | 8.66364E-07 | -2.78035E-08 | -2.07165E-10 | 2.17422E-12 | 7.11934E-13 | 1.13497E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 1 in text.md |
| bf | paraxial focus from the last surface |  | 42.62 | mm | 0.6 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms have the powers 2 and up, also odd ones, as printed. The term of power 2
  changes the focal length.
- The patent prints how far each aspheric surface departs from a sphere at a given height. These
  values follow from the terms to 1 percent, which confirms the terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
