# Endoscope objective, 7 elements, 0.38 mm, f/5.47

- lens: US8582217B2/example-4
- source: US8582217B2
- example: Example 4, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.38
- f_number: 5.47
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Medical Systems Corp. from the patent "Optical system for
endoscope". It has 7 elements with spherical surfaces only. The focal length is 0.38 mm at f/5.47,
with a half field of 100 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 100.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.149 | 0.3 | 2.00178 / 19.32 | element 1 |
| 2 | 0.625 | 0.29 | air |  |
| 3 | -3.207 | 0.25 | 2.0033 / 28.27 | element 2 |
| 4 | 1.159 | 0.5 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | -2.19 | 0.5 | 1.883 / 40.76 | element 3 |
| 7 | -1.346 | 0.05 | air |  |
| 8 | infinity | 0.65 | 1.64769 / 33.79 | element 4 |
| 9 | -1.484 | 0.05 | air |  |
| 10 | infinity | 0.6 | 1.51965 / 75.01 |  |
| 11 | infinity | 0.05 | air |  |
| 12 | 2.179 | 0.88 | 1.72916 / 54.68 | element 5 |
| 13 | -0.966 | 0.3 | 1.92286 / 18.9 | element 6 |
| 14 | 1.182 | 0.6 | 1.883 / 40.76 | element 7 |
| 15 | -7.929 | 0.25 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.01 | 1.51 / 63.01 |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | -0.02577 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.38 | mm | 0.006 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
