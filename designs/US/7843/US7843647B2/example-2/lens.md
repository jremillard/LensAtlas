# Zoom lens, 12 elements, 6.36 to 60 mm, f/2.7 to 5.9

- lens: US7843647B2/example-2
- source: US7843647B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.36 to 60
- f_number: 2.7 to 5.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Imaging apparatus, imaging method and high zoom
ratio zoom lens system". It has 12 elements and 2 aspheric surfaces. The focal length is 6.36 to 60
mm at f/2.7 to 5.9. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d20 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.36 | 2.7 | not given | 1.5322 | 22.72841 | 9.23659 | 2.52172 | 0.833682 |
| 2 | 28 | not given | not given | 16.37499 | 7.26469 | 4.47495 | 20.12208 | 0.833991 |
| 3 | 60 | 5.9 | not given | 22.66404 | 2.92108 | 3.24643 | 33.21485 | 0.83433 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.0652 | 1.2 | 1.80384 / 33.89 | element 1 |
| 2 | 23.7762 | 3.6 | 1.696797 / 55.53 | element 2 |
| 3 | 215.8744 | 0.1 | air |  |
| 4 | 36.5812 | 2.3 | 1.49782 / 82.56 | element 3 |
| 5 | 2497.9174 | d5 | air |  |
| 6 | 60.2908 | 1.2 | 1.882997 / 40.76 | element 4 |
| 7 | 8.5204 | 3.3 | air |  |
| 8 | -12.7297 | 1.1 | 1.5168 / 64.1 | element 5, asphere |
| 9 | 10.7779 | 2.4 | 1.808095 / 22.76 | element 6 |
| 10 | 135.4699 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 14.139 | 2.3 | 1.49782 / 82.52 | element 7 |
| 13 | -19.3654 | 2.6 | air |  |
| 14 | -10.6233 | 1.1 | 1.84666 / 23.78 | element 8 |
| 15 | -19.04 | d15 | air |  |
| 16 | 68.4505 | 2.2 | 1.80432 / 40.87 | element 9 |
| 17 | -18.2949 | 0.1 | air | asphere |
| 18 | 9.14 | 3.6 | 1.49782 / 82.56 | element 10 |
| 19 | -19.6293 | 1.1 | 1.882997 / 40.76 | element 11 |
| 20 | 9.7796 | d20 | air |  |
| 21 | 12.6808 | 1.9 | 1.531717 / 48.84 | element 12 |
| 22 | 48.077 | 5.2 | air |  |
| 23 | infinity | 1.6 | 1.54437 / 70.51 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 |
|---|---|---|---|
| 8 | 0.4722 | -1.1708E-06 | 5.1816E-09 |
| 17 | -1.2417 | -8.0784E-08 | 1.5754E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.36 | mm | 0.0254 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.83352 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.83352 | mm | 0.014 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.83352 | mm | 0.03 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
