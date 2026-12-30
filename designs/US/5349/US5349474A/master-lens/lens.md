# Camera lens, 3 elements, 33.9 mm, f/3.6

- lens: US5349474A/master-lens
- source: US5349474A
- example: Master lens system in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.9
- f_number: 3.6
- half_field_deg: 32.11
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Rear converter lens". It has 3 elements
with spherical surfaces only. The focal length is 33.9 mm at f/3.6, with a half field of 32.11
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.11 degrees.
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
| 7 | infinity | 25.88128 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33.9 | mm | 0.136 | printed | Master lens system in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The rear converters of examples 1 to 5 are put behind this lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
