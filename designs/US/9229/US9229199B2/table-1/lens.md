# Zoom lens, 9 elements, 18.5 to 53.4 mm, f/3.6 to 5.88

- lens: US9229199B2/table-1
- source: US9229199B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 3.6 to 5.88
- half_field_deg: 39 to 14.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus, and method
for manufacturing zoom lens system". It has 9 elements and one aspheric surface. The focal length is
18.5 to 53.4 mm at f/3.6 to 5.88, with a half field of 39 to 14.92 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d5 | d17 |
|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | 39 | 34.89578 | 18.032802 |
| 2 | 28 | 4.38 | 27.15 | 17.29401 | 26.936728 |
| 3 | 53.4 | 5.88 | 14.92 | 0.98991 | 50.742925 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 330.559 | 1.6 | 1.883 / 40.77 | element 1 |
| 2 | 17 | 0.1 | 1.49521 / 56.34 | element 2 |
| 3 | 12.84 | 8.7841 | air | asphere |
| 4 | 35.0398 | 3.5 | 1.84666 / 23.78 | element 3 |
| 5 | 142.9846 | d5 | air |  |
| 6 | 17.2242 | 3.5 | 1.49782 / 82.56 | element 4 |
| 7 | -218.6039 | 0.1 | air |  |
| 8 | 26.4177 | 2 | 1.48749 / 70.45 | element 5 |
| 9 | 65.6239 | 2 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 15.9648 | 5 | 1.49782 / 82.56 | element 6 |
| 12 | -20.6539 | 3 | 1.883 / 40.77 | element 7 |
| 13 | 13.6534 | 3.0738 | air |  |
| 14 | 27.9861 | 10 | 1.49782 / 82.56 | element 8 |
| 15 | -24.9793 | 2.5 | air |  |
| 16 | -10.4022 | 2 | 1.5168 / 64.12 | element 9 |
| 17 | -14.0274 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.316 | -5.08061E-05 | -1.12876E-07 | 4.89934E-12 | -2.18843E-12 | -2.4867E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.03 | mm | 0.0721 | printed | lens table of Table 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.0 deg, position 1 | 21.6 | mm | 0.432 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.94 | mm | 0.108 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.74 | mm | 0.203 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 14.2482). The
  patent means something else, or the number was misread.
