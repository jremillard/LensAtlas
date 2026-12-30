# Camera lens, 6 elements, 53.5 mm, f/5.7

- lens: US5349474A/example-1
- source: US5349474A
- example: Master lens system and Example 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 53.5
- f_number: 5.7
- half_field_deg: 21.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Rear converter lens". It has 6 elements
with spherical surfaces only. The focal length is 53.5 mm at f/5.7, with a half field of 21.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.6 | 4.61 | 1.734 / 51.49 | element 1 |
| 2 | 27.705 | 0.59 | air |  |
| 3 | -35.292 | 0.8 | 1.68893 / 31.08 | element 2 |
| 4 | 11.277 | 1.54 | air |  |
| 5 | 41.741 | 1.3 | 1.79952 / 42.24 | element 3 |
| 6 | -21.781 | 1.09 | air |  |
| 7 | infinity | 2 | air | stop |
| 8 | -26.2238 | 0.9 | 1.85026 / 32.38 | element 4 |
| 9 | 27.4671 | 0.1 | air |  |
| 10 | 17.7483 | 1.627 | 1.5927 / 35.29 | element 5 |
| 11 | -10.1703 | 1.654 | air |  |
| 12 | -8.5073 | 0.954 | 1.81554 / 44.36 | element 6 |
| 13 | -17.6248 | 33.08001 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 53.5 | mm | 0.214 | printed | Master lens system and Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Master lens with a rear converter behind it. Surfaces 1 to 7 are the master lens, surfaces 8 to 13
  the converter.
- The table was read by an AI from the text of the patent and traced before it was taken.
