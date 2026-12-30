# Camera lens, 6 elements, 7.95 mm, f/2.8

- lens: US6285516B1/embodiment-2
- source: US6285516B1
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.95
- f_number: 2.8
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Photographic lens for electronic
still camera". It has 6 elements and 4 aspheric surfaces. The focal length is 7.95 mm at f/2.8, with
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
| 1 | -9.4169 | 0.5 | 1.64769 / 33.8 | element 1, asphere |
| 2 | 4.0706 | 0.41483 | air | asphere |
| 3 | 6.6582 | 1.81209 | 1.83481 / 42.7 | element 2 |
| 4 | -4.8288 | 0.52751 | air |  |
| 5 | infinity | 2.35381 | air | stop |
| 6 | -5.6655 | 1.27192 | 1.8061 / 40.7 | element 3, asphere |
| 7 | -3.9231 | 0.50109 | air | asphere |
| 8 | -4.8683 | 0.5 | 1.84666 / 23.8 | element 4 |
| 9 | 12.5212 | 0.216 | air |  |
| 10 | 21.8325 | 2.96379 | 1.83481 / 42.7 | element 5 |
| 11 | -5.6529 | 4.89364 | air |  |
| 12 | infinity | 1.78 | 1.5168 / 64.2 | element 6 |
| 13 | infinity | -0.04244332 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.0138888 | -3.537228E-03 | -9.052967E-05 | -1.53497E-05 | 1.334824E-07 |
| 2 | -0.449021 | 5.2239E-04 | -6.805936E-05 | -3.360619E-05 | 2.238202E-06 |
| 6 | -1.4438793 | 3.399553E-03 | 7.021907E-04 | -7.749326E-05 | -2.060855E-06 |
| 7 | -1.1080309 | 2.861609E-03 | 2.283381E-04 | 4.611875E-05 | -7.525463E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.95 | mm | 0.0318 | printed | Embodiment 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
