# Zoom lens, 5 elements, 6.4 to 18.2 mm, f/3.1 to 5.42

- lens: US7667900B2/example-2
- source: US7667900B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.4 to 18.2
- f_number: 3.1 to 5.42
- half_field_deg: 32.15 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system and optical apparatus using the
same". It has 5 elements and 4 aspheric surfaces. The focal length is 6.4 to 18.2 mm at f/3.1 to
5.42, with a half field of 32.15 to 11.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.05 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 6.4 | 3.1 | 32.15 | 10.79155 | 8.52883 | 0.914392 |
| 2 | 11 | 4 | 19.15 | 4.10717 | 12.41792 | 0.914164 |
| 3 | 18.2 | 5.42 | 11.7 | 0.42805 | 18.50519 | 0.913633 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -469.4821 | 1 | 1.8061 / 40.94 | element 1 |
| 2 | 4.8392 | 1.8 | air | asphere |
| 3 | 8.9995 | 1.6 | 1.80809 / 22.76 | element 2 |
| 4 | 27.5683 | d4 | air |  |
| 5 | 4.0126 | 2 | 1.6935 / 53.22 | element 3, asphere |
| 6 | -12.4122 | 0.1 | air | asphere |
| 7 | 20.7298 | 0.8 | 2.0033 / 28.27 | element 4 |
| 8 | 3.6444 | 0.8 | air |  |
| 9 | -21.3325 | 1.2 | 1.58332 / 59.1 | element 5 |
| 10 | -6.1453 | d10 | air | asphere |
| 11 | infinity | 0.76 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.5 | air |  |
| 13 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.0434 | -8.1229E-04 | -3.1846E-05 | 5.4833E-07 | -9.9535E-08 |
| 5 | -0.6219 | 5.4462E-05 | 2.7539E-05 | 0 | 0 |
| 6 | 0 | 2.9443E-03 | -1.141E-04 | 3.2302E-06 | 0 |
| 10 | 2.5947 | -1.4095E-04 | 9.7596E-05 | 1E-14 | 1E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.4 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.91466 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 11 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.91466 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 18.2 | mm | 0.0728 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.91466 | mm | 0.0091 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the lens table does not have it. The text says that it is next to the image side of the
  third lens, without a distance, so the middle of the air space is taken.
