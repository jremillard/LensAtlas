# Camera lens, 6 elements, 7.96 mm, f/2.8

- lens: US6285516B1/embodiment-3
- source: US6285516B1
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.96
- f_number: 2.8
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Photographic lens for electronic
still camera". It has 6 elements and 4 aspheric surfaces. The focal length is 7.96 mm at f/2.8, with
a half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.374 | 0.5 | 1.64769 / 33.8 | element 1, asphere |
| 2 | 4.1725 | 0.30365 | air | asphere |
| 3 | 6.0397 | 1.86555 | 1.83481 / 42.7 | element 2 |
| 4 | -5.0262 | 0.61037 | air |  |
| 5 | infinity | 2.46092 | air | stop |
| 6 | -4.9699 | 1.38991 | 1.8061 / 40.7 | element 3, asphere |
| 7 | -3.405 | 0.59011 | air | asphere |
| 8 | -4.4015 | 0.5 | 1.84666 / 23.8 | element 4 |
| 9 | 15.7131 | 0.216 | air |  |
| 10 | 31.958 | 3.18347 | 1.83481 / 42.7 | element 5 |
| 11 | -5.3586 | 4.62395 | air |  |
| 12 | infinity | 1.78 | 1.5168 / 64.2 | element 6 |
| 13 | infinity | -0.04257863 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.002984 | -3.65257E-03 | 2.397569E-04 | -7.167973E-05 | 3.974876E-06 |
| 2 | -0.5097605 | -4.599566E-04 | 5.444733E-04 | -1.625769E-04 | 1.319103E-05 |
| 6 | -1.0921658 | 1.621594E-05 | 1.008185E-03 | -1.258242E-04 | 1.483907E-06 |
| 7 | -0.5855829 | 2.267968E-03 | 2.679303E-04 | 3.484989E-05 | -5.803231E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.96 | mm | 0.0318 | printed | Embodiment 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
