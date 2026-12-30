# Zoom lens, 5 elements, 5.87 to 16.6 mm, f/2.92 to 4.84

- lens: US7667900B2/example-5
- source: US7667900B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.87 to 16.6
- f_number: 2.92 to 4.84
- half_field_deg: 34.35 to 12.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system and optical apparatus using the
same". It has 5 elements and 3 aspheric surfaces. The focal length is 5.87 to 16.6 mm at f/2.92 to
4.84, with a half field of 34.35 to 12.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.275 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 5.87 | 2.92 | 34.35 | 13.72252 | 8.37518 | 0.370149 |
| 2 | 9 | 3.44 | 23 | 6.6147 | 10.63169 | 0.370192 |
| 3 | 16.6 | 4.84 | 12.75 | 0.51181 | 16.11076 | 0.37031 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.0598 | 1 | 1.85135 / 40.1 | element 1 |
| 2 | 4.9359 | 1.75 | air | asphere |
| 3 | 7.8587 | 1.6 | 1.84666 / 23.78 | element 2 |
| 4 | 16.5416 | d4 | air |  |
| 5 | 4.6342 | 1.9 | 1.6935 / 53.31 | element 3 |
| 6 | -6517.435 | 0.55 | air | asphere |
| 7 | -70.0933 | 1.1 | 1.84666 / 23.78 | element 4 |
| 8 | 5.8445 | 0.3182 | air |  |
| 9 | 19.5418 | 1.15 | 1.7276 / 40.42 | element 5 |
| 10 | -11.2979 | d10 | air | asphere |
| 11 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.4 | air |  |
| 13 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.8234 | 4.2126E-04 | 1.2976E-06 | 1.8897E-07 | -2.8699E-09 |
| 6 | 0 | 1.0178E-03 | 1.1119E-05 | -9.6161E-06 | 5.5973E-07 |
| 10 | 11.2503 | 1.8022E-03 | 6.4467E-05 | 3.2632E-05 | 2.756E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.87 | mm | 0.0235 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.37 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 9 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.37 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 16.6 | mm | 0.0664 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.37 | mm | 0.0083 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the lens table does not have it. The text says that it is next to the object side of the
  fourth lens, without a distance, so the middle of the air space is taken.
