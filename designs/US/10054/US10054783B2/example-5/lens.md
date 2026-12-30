# Endoscope objective, 5 elements, 1.99 mm, f/4.55

- lens: US10054783B2/example-5
- source: US10054783B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.99
- f_number: 4.55
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Endoscope objective optical system".
It has 5 elements with spherical surfaces only. The focal length is 1.99 mm at f/4.55, with a half
field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.825 | 1.882997 / 40.765 |  |
| 2 | infinity | 0.825 | 1.882997 / 40.765 |  |
| 3 | infinity | 0.1 | air |  |
| 4 | infinity | 0.55 | 1.882997 / 40.76 |  |
| 5 | infinity | 0.55 | 1.882997 / 40.765 |  |
| 6 | infinity | 0.1 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | infinity | 0.55 | 1.882997 / 40.765 |  |
| 9 | infinity | 0.55 | 1.882997 / 40.765 |  |
| 10 | infinity | 0.23 | air |  |
| 11 | -1.295 | 0.25 | 1.518229 / 58.902 | element 1 |
| 12 | infinity | 0.55 | 1.882997 / 40.765 | element 2 |
| 13 | -1.953 | 0.03 | air |  |
| 14 | 7.916 | 0.5 | 1.882997 / 40.765 | element 3 |
| 15 | -6.283 | 0.03 | air |  |
| 16 | 2.316 | 0.7 | 1.693495 / 50.811 | element 4 |
| 17 | -5.137 | 0.25 | 1.95906 / 17.471 | element 5 |
| 18 | 3.222 | 0.658 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.142 |  |
| 20 | infinity | 0.7 | 1.617722 / 49.832 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.99 | mm | 0.00796 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field was added in the second check from the text of the patent.
- The stop was added in the second check from the text of the patent. The table marks it.
