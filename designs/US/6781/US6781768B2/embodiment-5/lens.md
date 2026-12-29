# Zoom lens, 6 elements, 5 to 14.3 mm, f/2.7 to 5.1

- lens: US6781768B2/embodiment-5
- source: US6781768B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 14.3
- f_number: 2.7 to 5.1
- half_field_deg: 32.4 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom len system". It has 6 elements and one
aspheric surface. The focal length is 5 to 14.3 mm at f/2.7 to 5.1, with a half field of 32.4 to
11.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 5 | 2.7 | 32.4 | 17.25 | 2 | 0.007775 |
| 2 | 8.5 | 3.6 | 19.7 | 7.85 | 6.01 | 0.011036 |
| 3 | 14.3 | 5.1 | 11.9 | 2.4 | 12.65 | 0.021959 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 292.695 | 0.8 | 1.804 / 46.6 | element 1 |
| 2 | 6.432 | 2.6 | air |  |
| 3 | 46.69 | 2 | 1.68893 / 31.1 | element 2 |
| 4 | -23.098 | d4 | air | asphere |
| 5 | infinity | 0.6 | air | stop |
| 6 | 15.974 | 2.21 | 1.804 / 46.6 | element 3 |
| 7 | -25.29 | 0.2 | air |  |
| 8 | 6.185 | 2.43 | 1.70154 / 41.2 | element 4 |
| 9 | -9.06 | 2.6 | 1.80518 / 25.4 | element 5 |
| 10 | 3.612 | d10 | air |  |
| 11 | 10.694 | 2.3 | 1.64 / 60.1 | element 6 |
| 12 | -22.597 | 2.4 | air |  |
| 13 | infinity | 2 | 1.51633 / 64.1 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -3.06948E-04 | 1.23092E-06 | -2.26782E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.72 | mm | 0.0149 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 8.5 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.72 | mm | 0.0149 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 14.3 | mm | 0.0572 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.72 | mm | 0.0149 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 3.74093). The
  patent means something else, or the number was misread.
- Stop: the text puts it 0.6 mm in front of surface 5 of the patent. It has its own row here,
  surface 5, and the numbers of the surfaces behind it are one higher than in the patent. The space
  in front of it, d4, is 0.6 mm shorter than printed.
