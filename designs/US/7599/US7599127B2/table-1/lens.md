# Zoom lens, 5 elements, 5.95 to 17.2 mm, f/2.91 to 4.98

- lens: US7599127B2/table-1
- source: US7599127B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.95 to 17.2
- f_number: 2.91 to 4.98
- half_field_deg: 33.95 to 12.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 5 elements and 3
aspheric surfaces. The focal length is 5.95 to 17.2 mm at f/2.91 to 4.98, with a half field of 33.95
to 12.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 5.95 | 2.91 | 33.95 | 12.61817 | 7.6598 | 1.861618 |
| 2 | 9 | 3.46 | 23.1 | 6.60987 | 10.31884 | 1.861647 |
| 3 | 17.2 | 4.98 | 12.35 | 1.0219 | 17.46775 | 1.861649 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.2937 | 1.0287 | 1.806098 / 40.88 | element 1 |
| 2 | 4.4955 | 1.7775 | air | asphere |
| 3 | 8.0972 | 1.3 | 1.84666 / 23.78 | element 2 |
| 4 | 19.2129 | d4 | air |  |
| 5 | 4.9081 | 1.8 | 1.63246 / 63.76 | element 3, asphere |
| 6 | -65.8043 | 0.5 | air | asphere |
| 7 | infinity | 0.6263 | air | stop |
| 8 | -7147.4835 | 0.8 | 1.85026 / 32.35 | element 4 |
| 9 | 4.7657 | 0.3 | air |  |
| 10 | 8.7802 | 1.4 | 1.618 / 63.38 | element 5 |
| 11 | -9.6008 | d11 | air |  |
| 12 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.5059 | -1.36E-04 | -2.7498E-06 | -3.5593E-07 | 2.6067E-09 |
| 5 | -0.2256 | -3.025E-04 | -1.6176E-05 | 1.432E-14 | 1.5867E-16 |
| 6 | -752.1888 | 1.5083E-05 | 1E-12 | 1E-14 | 1E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.95 | mm | 0.0238 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.96141 | mm | 0.00785 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 9 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.96141 | mm | 0.00785 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 17.2 | mm | 0.0688 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.96141 | mm | 0.0086 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 1.86162),
  `bf_2` (calculated 1.86165), `bf_3` (calculated 1.86165). The patent means something else, or the
  number was misread.
