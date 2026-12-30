# Zoom lens for a compact camera, 5 elements, 39.3 to 87.3 mm, f/3.6 to 8

- lens: US5541773A/example-5
- source: US5541773A
- example: Example 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 87.3
- f_number: 3.6 to 8
- half_field_deg: 27.9 to 13.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact 35 mm film camera. Two groups: the first is positive, the second negative;
zooming changes the one space between them. 5 elements, 3 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39.3 | 3.6 | 27.9 | 15.6489 | 8.58 |
| 2 | 58.6 | 5.3 | 19.82 | 7.7855 | 27.65 |
| 3 | 87.3 | 8 | 13.8 | 2.5505 | 55.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.8618 | 2.972 | 1.49241 / 57.66 | element 1, asphere |
| 2 | 21.5741 | 3 | air | asphere |
| 3 | 45.5607 | 1.5 | 1.80610 / 33.27 | element 2 |
| 4 | 17.2884 | 4.805 | 1.51633 / 64.15 | element 3 |
| 5 | -14.1883 | 1 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -35.8786 | 3.8 | 1.58144 / 40.75 | element 4 |
| 8 | -15.9844 | 3.541 | air |  |
| 9 | -10.8629 | 1.5 | 1.61700 / 62.79 | element 5, asphere |
| 10 | -2837.7511 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.9715 | -2.0398E-04 | -1.0877E-06 | -6.6569E-09 | 1.4048E-10 |
| 2 | -0.5379 | -1.5556E-04 | -8.6412E-07 | 3.7076E-09 | 1.449E-10 |
| 9 | -0.841 | -2.8298E-05 | -1.9299E-07 | 2.4336E-09 | -1.2189E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.7074 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 58.6 | mm | 1.0548 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 87.3 | mm | 1.5714 | printed | lens table of Example 5 in text.md |
| bf_1 | back focal distance | position 1 | 8.58 | mm | 0.02 | printed | lens table of Example 5 in text.md |
| bf_2 | back focal distance | position 2 | 27.65 | mm | 0.028 | printed | lens table of Example 5 in text.md |
| bf_3 | back focal distance | position 3 | 55.8 | mm | 0.056 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths in the head of the table are the design values; the calculated ones are up to
  0.5 percent off, in most examples alike. The printed back focal distances follow to 0.02 mm, which
  proves the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
