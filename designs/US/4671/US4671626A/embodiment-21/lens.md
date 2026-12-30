# Camera lens, 5 elements, 100 mm, f/1.7

- lens: US4671626A/embodiment-21
- source: US4671626A
- example: Embodiment 21 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.7
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Photographic lens system". It has
5 elements and 2 aspheric surfaces. The focal length is 100 mm at f/1.7, with a half field of 23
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
| 1 | 59.642 | 8.8 | 1.807 / 39.71 | element 1 |
| 2 | 283.016 | 0.31 | air |  |
| 3 | 40.743 | 7.64 | 1.7725 / 49.77 | element 2 |
| 4 | 55.628 | 3.9 | air |  |
| 5 | 157.384 | 2 | 1.75 / 25.14 | element 3 |
| 6 | 28.545 | 20.85 | air |  |
| 7 | -27.39 | 5.54 | 1.5916 / 30.9 | element 4, asphere |
| 8 | -35.937 | 0.31 | air | asphere |
| 9 | 433.253 | 9.5 | 1.6583 / 58.52 | element 5 |
| 10 | -48.876 | 71.70093 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -4.1966266E-07 | 4.5895292E-10 | 3.267012E-12 | 5.326831E-14 | -1.6066657E-16 |
| 8 | 0 | 1.0863225E-07 | -4.6792523E-09 | 3.1562336E-11 | -5.7665068E-14 | 2.2712799E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
