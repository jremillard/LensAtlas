# Zoom lens, 8 elements, 4.4 to 11.01 mm, f/2.8 to 4.6

- lens: US6191896B1/example-2
- source: US6191896B1
- example: Example 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 11.01
- f_number: 2.8 to 4.6
- half_field_deg: 36.05 to 16.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 8 elements and 2 aspheric surfaces. The focal length is 4.4 to 11.01 mm at f/2.8 to
4.6, with a half field of 36.05 to 16.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 2.8 | 36.05 | 6.98 | 0.7 | 2.75 | 0.8 | 2.888193 |
| 2 | 7.5 | not given | not given | 2.64 | 1.62 | 1.83 | 3.47 | 2.874235 |
| 3 | 11.01 | 4.6 | 16.2 | 0.8 | 2.7 | 0.75 | 6.07 | 2.843133 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.343 | 1 | 1.659275 / 57.1 | element 1 |
| 2 | 4.693 | 1.35 | air |  |
| 3 | 7.82 | 1 | 1.697 / 55.5 | element 2 |
| 4 | 4.386 | 1.02 | air |  |
| 5 | 8.193 | 1.35 | 1.847 / 23.8 | element 3, asphere |
| 6 | 9.56 | d6 | air |  |
| 7 | 17.115 | 1.5 | 1.494952 / 69.4 | element 4 |
| 8 | -8.881 | 0.2 | air |  |
| 9 | 4.859 | 1.51 | 1.487 / 70.4 | element 5 |
| 10 | 70.517 | 0.7 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -13.721 | 1 | 1.847 / 23.8 | element 6 |
| 13 | 21.968 | d13 | air |  |
| 14 | 7.132 | 1.26 | 1.578153 / 61.7 | element 7 |
| 15 | 168.746 | d15 | air | asphere |
| 16 | infinity | 3 | 1.51633 / 64.2 | element 8 |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 7.41955E-04 | 3.25222E-05 | 9.26293E-07 | 5.54121E-08 |
| 15 | 0 | 2.52516E-03 | 1.90859E-04 | -4.95038E-05 | 5.47322E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.0176 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 7.5 | mm | 0.03 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 11.01 | mm | 0.044 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 11.065). The
  printed focal lengths are rounded or belong to slightly other spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
