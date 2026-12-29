# Telephoto lens, 3 elements, 28 to 52.63 mm, f/6.73 to 12.66

- lens: US6147813A/example-4
- source: US6147813A
- example: Example 4, in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere, conic, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28 to 52.63
- f_number: 6.73 to 12.66
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Fuji Photo Film Co., Ltd. from the patent "Zoom lens". It has 3 elements and 5
aspheric surfaces. The focal length is 28 to 52.63 mm at f/6.73 to 12.66. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 28 | 6.73 | not given | 22.5567 | 5.147297 |
| 2 | 34.19 | 9.42 | not given | 16.1664 | 18.332507 |
| 3 | 52.63 | 12.66 | not given | 12.0877 | 34.153743 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.8628 | 1.79176 | 1.745816 / 40.5067 | element 1, conic |
| 2 | 2644.19 | 0.637172 | air | conic |
| 3 | 79.7756 | 3 | 1.487 / 70.4 | element 2, conic |
| 4 | -6.35765 | d4 | air | conic |
| 5 | -13.9 | 1 | 1.514065 / 67.6202 | element 3, conic |
| 6 | -3428.52 | d6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 2 | -0.000119981 | 0.00000679573 | 0.00000195571 | -0.000000111746 |
| 2 | -30 | 0.000370154 | 0.0000260993 | 0.00000706261 | -0.0000000428441 |
| 3 | -20 | -0.000413298 | -0.000011006 | 0.00000822929 | -0.00000018046 |
| 4 | 0.192031 | -0.000240194 | -0.0000077286 | -0.00000060101 | 0.0000000275109 |
| 5 | -1.032804 | -0.0000647806 | -0.00000061264 | 0.00000000817107 | -0.000000000046354 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28 | mm | 0.112 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 34.19 | mm | 0.137 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 52.63 | mm | 0.211 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the first term of the asphere as a Y², which is a misprint for a Y⁴.
- The focal length of the middle position, 34.19, is a misprint: the F-number 9.42 and the spaces
  give 39.2 mm.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 39.1998). The
  patent means something else, or the number was misread.
