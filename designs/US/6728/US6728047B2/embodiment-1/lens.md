# Camera lens, 4 elements, 5.57 mm, f/2.57

- lens: US6728047B2/embodiment-1
- source: US6728047B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.57
- f_number: 2.57
- half_field_deg: 30.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Corporation from the patent "Compact photographing lens". It has 4 elements
and 4 aspheric surfaces. The focal length is 5.57 mm at f/2.57, with a half field of 30.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.31 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.72 | 2.09 | 1.58913 / 61.2 | element 1 |
| 2 | -3.72 | 0.5 | 1.84666 / 23.8 | element 2 |
| 3 | -10.614 | 0.65 | air |  |
| 4 | -1.802 | 1.37 | 1.492 / 57 | element 3, asphere |
| 5 | -2.351 | 0.15 | air | asphere |
| 6 | 1.793 | 1.03 | 1.492 / 57 | element 4, asphere |
| 7 | 1.739 | 1.64 | air | asphere |
| 8 | infinity | 0.7 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.360578 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -4.25263 | -2.02582E-02 | 7.67839E-03 | -6.13225E-04 | -2.27421E-05 |
| 5 | -0.425938 | 5.90005E-03 | 4.41089E-03 | -1.7451E-04 | 6.98329E-06 |
| 6 | -2.25148 | -6.40257E-03 | 6.87751E-04 | -4.77388E-05 | 4.36413E-07 |
| 7 | -1.52466 | -2.01441E-02 | 2.49116E-03 | -1.82733E-04 | 4.16662E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.57 | mm | 0.0223 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
