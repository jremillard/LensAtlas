# Zoom lens, 10 elements, 18.5 to 53.4 mm, f/4.09 to 5.86

- lens: US9229199B2/example-3
- source: US9229199B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 4.09 to 5.86
- half_field_deg: 40 to 14.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus, and method
for manufacturing zoom lens system". It has 10 elements and one aspheric surface. The focal length
is 18.5 to 53.4 mm at f/4.09 to 5.86, with a half field of 40 to 14.96 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d5 | d18 |
|---|---|---|---|---|---|
| 1 | 18.5 | 4.09 | 40 | 34.93211 | 17.969837 |
| 2 | 28 | 4.15 | 27.42 | 17.33034 | 26.873721 |
| 3 | 53.4 | 5.86 | 14.96 | 1.02623 | 50.679888 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 192.4821 | 1.6 | 1.883 / 40.77 | element 1 |
| 2 | 17 | 0.05 | 1.49521 / 56.34 | element 2 |
| 3 | 14.012 | 8.4428 | air | asphere |
| 4 | 30.3318 | 3.5 | 1.80809 / 22.79 | element 3 |
| 5 | 72.5178 | d5 | air |  |
| 6 | 17.8809 | 3.5 | 1.5168 / 64.12 | element 4 |
| 7 | -94.2081 | 0.1 | air |  |
| 8 | 19.8773 | 2 | 1.5168 / 64.12 | element 5 |
| 9 | 30.3413 | 2 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 17.2606 | 4 | 1.51823 / 58.89 | element 6 |
| 12 | -18.9993 | 3 | 1.834 / 37.17 | element 7 |
| 13 | 13.4646 | 3.6127 | air |  |
| 14 | 29.2549 | 8.6302 | 1.49782 / 82.56 | element 8 |
| 15 | -19.8743 | 2 | 1.7725 / 49.61 | element 9 |
| 16 | -24.7511 | 2.5 | air |  |
| 17 | -10.9147 | 2 | 1.5168 / 64.12 | element 10 |
| 18 | -14.0274 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.5374 | -2.54727E-05 | 2.5379E-08 | -3.22292E-10 | 1.25143E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.97 | mm | 0.0719 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 40.0 deg, position 1 | 21.6 | mm | 0.432 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.87 | mm | 0.107 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.68 | mm | 0.203 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 14.251). The
  patent means something else, or the number was misread.
