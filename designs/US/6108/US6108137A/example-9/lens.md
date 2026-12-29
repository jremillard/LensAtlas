# Camera lens, 7 elements, 39 to 136 mm, f/4.33 to 10.99

- lens: US6108137A/example-9
- source: US6108137A
- example: Example 9, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 39 to 136
- f_number: 4.33 to 10.99
- half_field_deg: 28.06 to 8.88
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens system". It has 7 elements and 2
aspheric surfaces. The focal length is 39 to 136 mm at f/4.33 to 10.99, with a half field of 28.06
to 8.88 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 39 | 4.33 | 28.06 | 1 | 18.0031 | 7.831004 |
| 2 | 70 | 6.68 | 16.57 | 12.1212 | 8.5086 | 30.205412 |
| 3 | 100 | 8.59 | 11.91 | 18.9293 | 4.2247 | 49.789501 |
| 4 | 136 | 10.99 | 8.885 | 22.8092 | 1.3 | 73.640166 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.8631 | 1 | 1.8061 / 33.27 | element 1 |
| 2 | -68.7903 | 0.1 | air |  |
| 3 | 36.6795 | 2.2 | 1.48749 / 70.45 | element 2 |
| 4 | -58.0225 | d4 | air |  |
| 5 | infinity | 3 | air | stop |
| 6 | -13.6114 | 2.55 | 1.48749 / 70.45 | element 3 |
| 7 | 33.2098 | 0.1 | air |  |
| 8 | 14.3999 | 3 | 1.8045 / 39.63 | element 4 |
| 9 | 8.1914 | 3.3 | 1.60602 / 57.44 | element 5 |
| 10 | -15.4342 | d10 | air | asphere |
| 11 | -55.7284 | 2 | 1.82027 / 29.69 | element 6, asphere |
| 12 | -43.9229 | 4 | air |  |
| 13 | -15.5603 | 1 | 1.618 / 63.38 | element 7 |
| 14 | 671.4646 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0.063 | 6.7263E-05 | -9.0884E-07 | 6.0995E-08 | -1.4398E-09 |
| 11 | -4.0744 | 2.2711E-05 | -4.8363E-08 | 4.5123E-10 | -2.7423E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Example 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.0829 | mm | 0.0323 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.8947 | mm | 0.124 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 100 | mm | 0.4 | printed | lens table of Example 9 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.1885 | mm | 0.201 | printed | lens table of Example 9 in text.md |
| f_4 | focal length | position 4 | 136 | mm | 0.544 | printed | lens table of Example 9 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 74.3211 | mm | 0.297 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 10 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 7.831), `bf_2`
  (calculated 30.2054), `bf_3` (calculated 49.7895), `bf_4` (calculated 73.6402). The patent means
  something else, or the number was misread.
