# Projection lens, 5 elements, 100 mm, f/1.3

- lens: US4453178A/example-2
- source: US4453178A
- example: Example 2 in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.3
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection television
apparatus". It has 5 elements with spherical surfaces only. The focal length is 100 mm at f/1.3,
with a half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.7 | 7.78 | 1.589 / 61 | element 1 |
| 2 | 58.3 | 44.9 | air |  |
| 3 | 96.5 | 23.7 | 1.67 / 47.4 | element 2 |
| 4 | -665.8 | 25.9 | air |  |
| 5 | -142.3 | 8.6 | 1.648 / 33.6 | element 3 |
| 6 | 115.7 | 14.2 | air |  |
| 7 | 3484 | 25 | 1.589 / 61 | element 4 |
| 8 | -83 | 0.09 | air |  |
| 9 | 141.8 | 20.8 | 1.589 / 61 | element 5 |
| 10 | -316 | 117 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 2 in text.md |
| bf | paraxial focus from the last surface |  | 117 | mm | 0.6 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 8 is printed as -83.6, the number of example 1, and
  taken as -83.0. The focal length is then 99.94 mm and the image distance 117.01 mm (printed 100
  and 117); as printed they are 100.57 and 117.84. No other single digit gives both.
- The patent prints the indices with three decimals.
- The table was read by an AI from the text of the patent and traced before it was taken.
