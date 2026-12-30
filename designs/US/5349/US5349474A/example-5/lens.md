# Camera lens, 6 elements, 63.7 mm, f/6.8

- lens: US5349474A/example-5
- source: US5349474A
- example: Master lens system and Example 5 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 63.7
- f_number: 6.8
- half_field_deg: 18.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Rear converter lens". It has 6 elements
with spherical surfaces only. The focal length is 63.7 mm at f/6.8, with a half field of 18.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.5 degrees.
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
| 8 | -59.9726 | 0.8 | 1.85026 / 32.28 | element 4 |
| 9 | 16.477 | 0.231 | air |  |
| 10 | 13.3183 | 2.538 | 1.58362 / 30.37 | element 5 |
| 11 | -13.3183 | 2.397 | air |  |
| 12 | -9.9474 | 0.838 | 1.834 / 37.16 | element 6 |
| 13 | -24.2658 | 36.51224 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 63.7 | mm | 0.255 | printed | Master lens system and Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Master lens with a rear converter behind it. Surfaces 1 to 7 are the master lens, surfaces 8 to 13
  the converter.
- The table was read by an AI from the text of the patent and traced before it was taken.
