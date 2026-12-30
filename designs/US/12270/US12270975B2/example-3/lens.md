# Camera lens, 5 elements, 16 mm, f/10.67

- lens: US12270975B2/example-3
- source: US12270975B2
- example: Example 3, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16
- f_number: 10.67
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SONY GROUP CORPORATION from the patent "Imaging optical system and imaging
apparatus". It has 5 elements with spherical surfaces only. The focal length is 16 mm at f/10.67.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 2.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.02 | air | stop |
| 2 | infinity | 1.1 | 1.5168 / 64.1664 | phase plate |
| 3 | infinity | 0.5 | air |  |
| 4 | infinity | 0.02 | air |  |
| 5 | infinity | 1.1 | 1.5168 / 64.1664 |  |
| 6 | infinity | 0.5 | air |  |
| 7 | 5.766 | 2.948 | 1.72916 / 54.6727 | element 1 |
| 8 | -10.279 | 0.444 | air |  |
| 9 | -6.207 | 0.7 | 1.64769 / 33.84 | element 2 |
| 10 | 5.158 | 4.036 | air |  |
| 11 | 31.485 | 1.906 | 1.83481 / 42.7208 | element 3 |
| 12 | -12.249 | 3.022 | air |  |
| 13 | -5.5 | 0.6 | 1.62004 / 36.3 | element 4 |
| 14 | -64.086 | 0.3 | air |  |
| 15 | -38.253 | 1.591 | 1.72916 / 54.6727 | element 5 |
| 16 | -7.424 | 1 | air |  |
| 17 | infinity | 0.5 | 1.5168 / 64.1973 |  |
| 18 | infinity | 1 | air |  |
| 19 | infinity | 0.5 | 1.5168 / 64.1973 |  |
| 20 | infinity | 0.746 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16 | mm | 0.064 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The plate behind the stop is a phase plate of two birefringent rings (radii 0.259 and 0.580 mm,
  retardation 119.7 nm) that lengthens the depth of focus. The lens has it as a plain plate.
