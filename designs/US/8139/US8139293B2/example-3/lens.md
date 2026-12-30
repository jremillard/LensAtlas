# Zoom projection lens, 11 elements, 15.9 to 25.44 mm, f/2.42 to 3.05

- lens: US8139293B2/example-3
- source: US8139293B2
- example: Example 3 (Table 3) in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 15.9 to 25.44
- f_number: 2.42 to 3.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Premier Image Technology for a projector. The rows run from the screen
side to the display. It has 11 elements with spherical surfaces only. The focal length is 15.9 to
25.44 mm at f/2.42 to 3.05. The last block of glass stands for the prism and the cover glass of the
display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | d8 | d21 | d24 |
|---|---|---|---|---|---|---|
| 1 | 15.9 | 1700 | 2.42 | 20.33 | 25 | 0.1052017 |
| 2 | 25.44 | 1700 | 3.05 | 2.9 | 33.679 | 0.12615 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.13122 | 6.61506 | 1.496999 / 81.54589 | element 1 |
| 2 | 416.8309 | 0.1 | air |  |
| 3 | 31.41843 | 1.4 | 1.834807 / 42.71367 | element 2 |
| 4 | 16.35052 | 7.522747 | air |  |
| 5 | -1595.621 | 1.4 | 1.834807 / 42.71367 | element 3 |
| 6 | 22.45833 | 7.227141 | air |  |
| 7 | 29.05183 | 3.224321 | 1.805181 / 25.45642 | element 4 |
| 8 | 61.69639 | d8 | air |  |
| 9 | 127.0945 | 2.945785 | 1.834807 / 42.71367 | element 5 |
| 10 | -49.31761 | 0.1 | air |  |
| 11 | 21.98249 | 2.349194 | 1.834 / 37.34505 | element 6 |
| 12 | 36.48197 | 3.343024 | air |  |
| 13 | -27.82465 | 5.910529 | 1.71736 / 29.5005 | element 7 |
| 14 | -42.33013 | 1.651311 | air |  |
| 15 | 34.3971 | 2.385555 | 1.66672 / 48.29731 | stop |
| 16 | -34.3971 | 1.4 | 1.846663 / 23.78481 | element 9 |
| 17 | 21.61163 | 1.003401 | air |  |
| 18 | -102.2005 | 1.78602 | 1.834807 / 42.71367 | element 10 |
| 19 | -35.74867 | 0.1 | air |  |
| 20 | 2181.171 | 2.042137 | 1.834807 / 42.71367 | element 11 |
| 21 | -36.47281 | d21 | air |  |
| 22 | infinity | 1.05 | 1.5068 / 63.35 | glass block or cover glass |
| 23 | infinity | 1.11 | air |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.9 | mm | 0.084 | printed | Example 3 (Table 3) in text.md |
| f_2 | focal length | position 2 | 25.44 | mm | 0.102 | printed | Example 3 (Table 3) in text.md |
| f_1_8 | focal length of surfaces 1 to 8 alone | position 1 | -28.89 | mm | 0.116 | printed | Example 3 in text.md |
| f_9_21 | focal length of surfaces 9 to 21 alone | position 1 | 25.67 | mm | 0.103 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is an opaque layer on the front face of the eighth lens, surface 15.
- Space behind surface 10: the patent prints -49.31761, a copy of the radius before it. Used is 0.1,
  as in example 1, which is nearly the same lens; then both focal lengths and the image place come
  out.
- The table was read by an AI from the text of the patent and traced before it was taken.
