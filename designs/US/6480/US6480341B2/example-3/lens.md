# Zoom lens, 9 elements, 25.2001 to 66.5007 mm, f/4.1 to 7.98

- lens: US6480341B2/example-3
- source: US6480341B2
- example: Example 3 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 25.2001 to 66.5007
- f_number: 4.1 to 7.98
- half_field_deg: 41.615 to 17.605
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system". It has 9
elements and 4 aspheric surfaces. The focal length is 25.2001 to 66.5007 mm at f/4.1 to 7.98, with a
half field of 41.615 to 17.605 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 25.2001 | 4.1 | 41.615 | 2.6525 | 2.2903 | 6.3018 | 7.3825 |
| 2 | 38.0002 | 5.46 | 29.26 | 6.0056 | 1.6467 | 3.0283 | 17.7782 |
| 3 | 50.0004 | 6.45 | 22.915 | 9.9292 | 0.9749 | 1.7553 | 25.4696 |
| 4 | 66.5007 | 7.98 | 17.605 | 14.5172 | 0.4 | 0.6 | 35.2332 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -191.8003 | 0.9 | 1.84666 / 23.83 | element 1 |
| 2 | 173.9809 | 0.1 | air |  |
| 3 | 28.873 | 2.15 | 1.5168 / 64.2 | element 2 |
| 4 | -350.764 | d4 | air |  |
| 5 | -21.259 | 0.8 | 1.7433 / 49.23 | element 3, asphere |
| 6 | 13.1632 | 0.4 | air |  |
| 7 | 12.7103 | 1.5 | 1.80518 / 25.46 | element 4 |
| 8 | 28.4844 | d8 | air |  |
| 9 | infinity | 0.85 | air | stop |
| 10 | 13.6986 | 1.1 | 1.84666 / 23.83 | element 5 |
| 11 | 8.6695 | 3.7 | 1.755 / 52.32 | element 6 |
| 12 | 68.009 | 0.9 | air |  |
| 13 | 18.312 | 3.3 | 1.5168 / 64.2 | element 7 |
| 14 | -23.2702 | d14 | air | asphere |
| 15 | -49.3211 | 3.2 | 1.68893 / 31.16 | element 8, asphere |
| 16 | -32.8496 | 4.35 | air | asphere |
| 17 | -9.7623 | 1 | 1.755 / 52.32 | element 9 |
| 18 | -58.5399 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -3.4545E-05 | 7.209E-07 | -5.6478E-08 | 1.1608E-09 |
| 14 | 0 | 2.3931E-04 | 1.0889E-06 | -2.4407E-08 | 2.6165E-10 |
| 15 | -0.2271 | 1.334E-04 | 1.7026E-06 | -3.3442E-08 | 6.8392E-11 |
| 16 | 0 | 4.2502E-05 | 2.1853E-06 | -1.5369E-08 | -1.1296E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.2001 | mm | 0.101 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.3825 | mm | 0.1512006 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 38.0002 | mm | 0.152 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 17.7782 | mm | 0.2280012 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 50.0004 | mm | 0.2 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 25.4696 | mm | 0.3000024 | printed | Example 3 in text.md |
| f_4 | focal length | position 4 | 66.5007 | mm | 0.266 | printed | Example 3 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 35.2332 | mm | 0.3990042 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: C8 (A8) of surface 16 is printed as -1.5369 x 10^-10 and taken as -1.5369 x
  10^-8. The light is then sharp within 0.03 mm over the field at all four positions; as printed it
  misses by up to 3.7 mm at the edge.
- The table was read by an AI from the text of the patent and traced before it was taken.
