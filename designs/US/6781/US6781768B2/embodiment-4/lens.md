# Zoom lens, 6 elements, 5 to 14.3 mm, f/2.7 to 5.1

- lens: US6781768B2/embodiment-4
- source: US6781768B2
- example: Embodiment 4, in text.md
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

A zoom lens by PENTAX Corporation from the patent "Zoom len system". It has 6 elements and 2
aspheric surfaces. The focal length is 5 to 14.3 mm at f/2.7 to 5.1, with a half field of 32.4 to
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
| 1 | 5 | 2.7 | 32.4 | 16.88 | 2.2 | 0.015016 |
| 2 | 8.5 | 3.6 | 19.6 | 7.8 | 6.18 | 0.023363 |
| 3 | 14.3 | 5.1 | 11.9 | 2.54 | 12.77 | 0.043949 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 554.227 | 0.8 | 1.7725 / 49.6 | element 1 |
| 2 | 6.253 | 2.17 | air |  |
| 3 | 23.979 | 2 | 1.68893 / 31.1 | element 2, asphere |
| 4 | -42.308 | d4 | air | asphere |
| 5 | infinity | 0.6 | air | stop |
| 6 | 14.2 | 3.77 | 1.6968 / 55.5 | element 3 |
| 7 | -22.274 | 0.2 | air |  |
| 8 | 5.736 | 2.8 | 1.6968 / 55.5 | element 4 |
| 9 | -4.941 | 1.48 | 1.7495 / 35 | element 5 |
| 10 | 3.605 | d10 | air |  |
| 11 | 15.155 | 2 | 1.6968 / 55.5 | element 6 |
| 12 | -20.71 | 2.8 | air |  |
| 13 | infinity | 2 | 1.51633 / 64.1 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 2.41384E-05 | 1.39743E-06 | 3.22843E-07 |
| 4 | 0 | -3.25753E-04 | 2.84317E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.12 | mm | 0.0165 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 8.5 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.12 | mm | 0.0165 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 14.3 | mm | 0.0572 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.12 | mm | 0.0165 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 4.14234),
  `bf_3` (calculated 4.16292). The patent means something else, or the number was misread.
- Stop: the text puts it 0.6 mm in front of surface 5 of the patent. It has its own row here,
  surface 5, and the numbers of the surfaces behind it are one higher than in the patent. The space
  in front of it, d4, is 0.6 mm shorter than printed.
