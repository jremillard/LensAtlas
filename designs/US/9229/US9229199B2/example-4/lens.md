# Zoom lens, 10 elements, 18.5 to 53.4 mm, f/4.2 to 5.91

- lens: US9229199B2/example-4
- source: US9229199B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 4.2 to 5.91
- half_field_deg: 38.99 to 14.94
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus, and method
for manufacturing zoom lens system". It has 10 elements and one aspheric surface. The focal length
is 18.5 to 53.4 mm at f/4.2 to 5.91, with a half field of 38.99 to 14.94 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d17 | d19 |
|---|---|---|---|---|---|---|
| 1 | 18.5 | 4.2 | 38.99 | 34.94688 | 0.42388 | 17.525561 |
| 2 | 28 | 4.7 | 27.17 | 17.32145 | 9.1784 | 17.525664 |
| 3 | 53.4 | 5.91 | 14.94 | 0.99544 | 32.58522 | 17.526156 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.6656 | 1.6 | 1.883 / 40.77 | element 1 |
| 2 | 16 | 0.1 | 1.49521 / 56.34 | element 2 |
| 3 | 12.4224 | 7.9955 | air | asphere |
| 4 | 27.3779 | 3.5 | 1.84666 / 23.78 | element 3 |
| 5 | 65.4766 | d5 | air |  |
| 6 | 18.6423 | 3.5 | 1.49782 / 82.56 | element 4 |
| 7 | -64.7904 | 0.1 | air |  |
| 8 | 21.3192 | 2 | 1.5168 / 64.12 | element 5 |
| 9 | 30.7902 | 2 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 16.7175 | 4 | 1.51823 / 58.89 | element 6 |
| 12 | -18.8232 | 3 | 1.834 / 37.17 | element 7 |
| 13 | 15.1525 | 6.6162 | air |  |
| 14 | 45.0398 | 5.4451 | 1.49782 / 82.56 | element 8 |
| 15 | -20.8277 | 2.2 | air |  |
| 16 | -11.5228 | 2 | 1.5168 / 64.12 | element 9 |
| 17 | -17.8355 | d17 | air |  |
| 18 | -98 | 2 | 1.62004 / 36.24 | element 10 |
| 19 | -100 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.6195 | -2.43458E-05 | -1.67367E-08 | -1.81369E-10 | -5.31979E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.53 | mm | 0.0701 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.99 deg, position 1 | 21.6 | mm | 0.432 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.53 | mm | 0.0701 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 17.53 | mm | 0.0701 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 14.2508). The
  patent means something else, or the number was misread.
