# Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.9

- lens: US8144403B2/example-2
- source: US8144403B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 3.6 to 5.9
- half_field_deg: 38.5 to 14.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus, and method
for zooming". It has 12 elements and one aspheric surface. The focal length is 18.5 to 53.4 mm at
f/3.6 to 5.9, with a half field of 38.5 to 14.73 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | 38.5 | 29.64512 | 4.62345 | 13.98949 | 38.007847 |
| 2 | 34.5 | 4.5 | 22.32 | 8.34493 | 9.94 | 8.67294 | 53.460224 |
| 3 | 53.4 | 5.9 | 14.73 | 0.69999 | 13.85545 | 4.75748 | 72.767487 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 369.9545 | 1.8 | 1.5168 / 64.1 | element 1 |
| 2 | 20.5384 | 0.15 | 1.55389 / 38.09 | element 2 |
| 3 | 17.2149 | 14.99912 | air | asphere |
| 4 | 116.4929 | 1.2 | 1.5168 / 64.1 | element 3 |
| 5 | 19.4742 | 1.4157 | air |  |
| 6 | 20.6825 | 3 | 1.72825 / 28.46 | element 4 |
| 7 | 34.9223 | d7 | air |  |
| 8 | 27.5244 | 1 | 1.805181 / 25.43 | element 5 |
| 9 | 15.2997 | 3.6 | 1.51742 / 52.31 | element 6 |
| 10 | -211.5224 | 0.2 | air |  |
| 11 | 24.4994 | 2 | 1.5168 / 64.1 | element 7 |
| 12 | -349.4927 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | -45.1847 | 2.5 | 1.85026 / 32.35 | element 8 |
| 15 | -12.6153 | 1 | 1.772499 / 49.61 | element 9 |
| 16 | 60.8382 | d16 | air |  |
| 17 | -458.9291 | 2.5 | 1.49782 / 82.52 | element 10 |
| 18 | -25.0881 | 0.1 | air |  |
| 19 | 59.5878 | 5.8 | 1.518601 / 69.98 | element 11 |
| 20 | -16.3083 | 1 | 1.800999 / 34.96 | element 12 |
| 21 | -59.4555 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.0538 | 3.2841E-05 | -4.8812E-08 | 8.7157E-11 | -8.7141E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.00787 | mm | 0.152 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.5 deg, position 1 | 14 | mm | 0.28 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 34.5 | mm | 0.138 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.4602 | mm | 0.214 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.76736 | mm | 0.291 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 12.7141). The
  patent means something else, or the number was misread.
