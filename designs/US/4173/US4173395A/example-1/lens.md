# Wide-angle lens, 9 elements, 100 mm, f/3.5

- lens: US4173395A/example-1
- source: US4173395A
- example: Example 1 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle retrofocus lens
system". It has 9 elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a
half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 4.52 behind surface 10, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 207.46 | 5.36 | 1.51633 / 64.1 | element 1 |
| 2 | 76.973 | 25.89 | air |  |
| 3 | 168.06 | 9.82 | 1.58913 / 61.1 | element 2 |
| 4 | -656.53 | 0.18 | air |  |
| 5 | 57.78 | 5.71 | 1.51633 / 64.1 | element 3 |
| 6 | 34.36 | 17.86 | air |  |
| 7 | -234.66 | 38.39 | 1.51112 / 60.5 | element 4 |
| 8 | -654.36 | 0.36 | air |  |
| 9 | 119.4 | 10.71 | 1.834 / 37.3 | element 5 |
| 10 | -302.61 | 8.93 | air |  |
| 11 | -412.48 | 14.71 | 1.74077 / 27.8 | element 6 |
| 12 | 93.34 | 4.11 | air |  |
| 13 | -163.29 | 6.07 | 1.8044 / 39.6 | element 7 |
| 14 | -74.33 | 3.21 | air |  |
| 15 | -146.4 | 5.36 | 1.64769 / 33.8 | element 8 |
| 16 | 89.19 | 10.71 | 1.6968 / 55.5 | element 9 |
| 17 | -71.99 | 134.71 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface |  | 134.71 | mm | 0.07 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: calculated from the printed place of the entrance pupil, 0.724 focal lengths behind surface
  1.
- Two spaces are misprinted: d10 as 9.93 (used: 8.93) and d13 as 5.07 (used: 6.07, as in example 2).
  The table of coefficients proves both: the spherical coefficients S1, calculated from the table,
  agree with the printed ones up to surface 10 and then depart; with 8.93 they agree up to surface
  13, with 6.07 to the end. The focal length becomes 100.01 instead of 101.35 and the image distance
  134.72 instead of 135.15 (printed 134.71).
- The patent does not say where the diaphragm is. The entrance pupil is 0.724 focal lengths behind
  surface 1 (EP in the table of coefficients).
- The table was read by an AI from the text of the patent and traced before it was taken.
