# Zoom lens, 6 elements, 5 to 14.3 mm, f/2.7 to 5

- lens: US6781768B2/embodiment-3
- source: US6781768B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 14.3
- f_number: 2.7 to 5
- half_field_deg: 32.3 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom len system". It has 6 elements and one
aspheric surface. The focal length is 5 to 14.3 mm at f/2.7 to 5, with a half field of 32.3 to 11.9
degrees. The table gives 3 positions.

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
| 1 | 5 | 2.7 | 32.3 | 16.7 | 2 | 0.010022 |
| 2 | 8.5 | 3.6 | 19.5 | 7.61 | 5.61 | 0.014448 |
| 3 | 14.3 | 5 | 11.9 | 2.35 | 11.58 | 0.024965 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.215 | 0.8 | 1.804 / 46.6 | element 1 |
| 2 | 6.434 | 2.15 | air |  |
| 3 | 19.472 | 2 | 1.58547 / 29.9 | element 2 |
| 4 | -41.563 | d4 | air | asphere |
| 5 | infinity | 0.6 | air | stop |
| 6 | 13.94 | 2.32 | 1.72916 / 54.7 | element 3 |
| 7 | -17.597 | 0.2 | air |  |
| 8 | 4.73 | 2.51 | 1.48749 / 70.2 | element 4 |
| 9 | -7.89 | 2.01 | 1.65446 / 33.6 | element 5 |
| 10 | 3.261 | d10 | air |  |
| 11 | 11.202 | 2 | 1.58913 / 61.2 | element 6 |
| 12 | -16.561 | 2.2 | air |  |
| 13 | infinity | 2 | 1.51633 / 64.1 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -3.52213E-04 | 1.84945E-06 | -2.63058E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.52 | mm | 0.0141 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 8.5 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.52 | mm | 0.0141 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 14.3 | mm | 0.0572 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.52 | mm | 0.0141 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 3.54394). The
  patent means something else, or the number was misread.
- Stop: the text puts it 0.6 mm in front of surface 5 of the patent. It has its own row here,
  surface 5, and the numbers of the surfaces behind it are one higher than in the patent. The space
  in front of it, d4, is 0.6 mm shorter than printed.
