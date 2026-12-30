# Endoscope objective, 5 elements, 1.584 mm, f/4.48

- lens: US10054783B2/example-7
- source: US10054783B2
- example: Example 7, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.584
- f_number: 4.48
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Endoscope objective optical system".
It has 5 elements with spherical surfaces only. The focal length is 1.584 mm at f/4.48, with a half
field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.932838 | 0.2000473 | 1.806098 / 40.925996 | element 1 |
| 2 | 0.9752386 | 0.2364146 | air |  |
| 3 | infinity | 0.5 | 2.0033 / 28.27328 |  |
| 4 | infinity | 0.5 | 2.0033 / 28.27328 |  |
| 5 | infinity | 0.1 | air |  |
| 6 | infinity | 0.65 | 2.0033 / 28.27328 |  |
| 7 | infinity | 0.5 | 2.0033 / 28.27328 |  |
| 8 | infinity | 0.12 | air |  |
| 9 | infinity | 0.03 | air | stop |
| 10 | infinity | 0.600142 | 2.0033 / 28.27328 |  |
| 11 | infinity | 0.600142 | 2.0033 / 28.27328 |  |
| 12 | infinity | 0.13 | air |  |
| 13 | -4.357899 | 0.4000947 | 1.806098 / 40.881692 | element 2 |
| 14 | -2.450486 | 0.03 | air |  |
| 15 | 3.676665 | 0.5 | 1.882997 / 40.765107 | element 3 |
| 16 | -9.095195 | 0.3749307 | air |  |
| 17 | 3.451026 | 0.25 | 1.84666 / 23.77794 | element 4 |
| 18 | 1.273489 | 0.7 | 1.496999 / 81.545888 | element 5 |
| 19 | infinity | 0.03 | air |  |
| 20 | infinity | 0.3 | 1.51633 / 64.142022 |  |
| 21 | infinity | 1.840969 | air |  |
| 22 | infinity | 0.4000947 | 1.51633 / 64.142022 |  |
| 23 | infinity | 0.35 | 1.6135 / 50.2 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.584 | mm | 0.00634 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field was added in the second check from the text of the patent.
- The stop was added in the second check from the text of the patent. The table marks it.
