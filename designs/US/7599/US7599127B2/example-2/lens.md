# Zoom lens, 5 elements, 6.2 to 17.5 mm, f/3 to 5.3

- lens: US7599127B2/example-2
- source: US7599127B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.2 to 17.5
- f_number: 3 to 5.3
- half_field_deg: 33.05 to 12.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 5 elements and 3
aspheric surfaces. The focal length is 6.2 to 17.5 mm at f/3 to 5.3, with a half field of 33.05 to
12.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 6.2 | 3 | 33.05 | 13.61053 | 10.42386 | 0.911616 |
| 2 | 10 | 3.7 | 20.95 | 6.69822 | 14.08066 | 0.911391 |
| 3 | 17.5 | 5.3 | 12.15 | 1.86479 | 21.29803 | 0.910796 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.0413 | 1.2 | 1.8061 / 40.73 | element 1 |
| 2 | 4.8494 | 2.1 | air | asphere |
| 3 | 9.0059 | 1.6 | 1.808095 / 22.76 | element 2 |
| 4 | 21.2511 | d4 | air |  |
| 5 | 5.2425 | 1.8814 | 1.693501 / 53.21 | element 3, asphere |
| 6 | 95.8418 | 0.3165 | air |  |
| 7 | infinity | 0.5165 | air | stop |
| 8 | -13.5131 | 0.8 | 1.720467 / 34.71 | element 4 |
| 9 | 4.5 | 2.2 | 1.58913 / 61.14 | element 5 |
| 10 | -11.9515 | d10 | air | asphere |
| 11 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 12 | infinity | 0.4 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.8678 | 2.0972E-04 | 1.5784E-05 | -1.4532E-06 | 5.6321E-08 | -5.0215E-10 |
| 5 | -0.5742 | 4.6644E-04 | 2.0656E-05 | 1.668E-06 | 9.4682E-10 | 0 |
| 10 | -8.6137 | 9.0372E-04 | 6.5266E-05 | 9.096E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.2 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.9121 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 10 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.9121 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 17.5 | mm | 0.07 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.9121 | mm | 0.00875 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
