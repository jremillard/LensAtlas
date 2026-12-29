# Zoom lens, 6 elements, 5.8 to 16.5 mm, f/2.7 to 5.1

- lens: US6781768B2/embodiment-2
- source: US6781768B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 16.5
- f_number: 2.7 to 5.1
- half_field_deg: 32.6 to 12.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom len system". It has 6 elements and 2
aspheric surfaces. The focal length is 5.8 to 16.5 mm at f/2.7 to 5.1, with a half field of 32.6 to
12.1 degrees. The table gives 3 positions.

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
| 1 | 5.8 | 2.7 | 32.6 | 18.71 | 2.8 | 0.004393 |
| 2 | 9 | 3.4 | 21.7 | 9.55 | 6.88 | 0.005929 |
| 3 | 16.5 | 5.1 | 12.1 | 2 | 16.43 | 0.018008 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.795 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 7 | 3.23 | air |  |
| 3 | 71.672 | 2.3 | 1.58547 / 29.9 | element 2, asphere |
| 4 | -22.499 | d4 | air | asphere |
| 5 | infinity | 2.09 | air | stop |
| 6 | 11.535 | 3.51 | 1.6968 / 55.5 | element 3 |
| 7 | -27.648 | 0.2 | air |  |
| 8 | 7.156 | 3.03 | 1.48749 / 70.2 | element 4 |
| 9 | -7.156 | 2.23 | 1.64769 / 33.8 | element 5 |
| 10 | 4.626 | d10 | air |  |
| 11 | 12.44 | 2.5 | 1.6968 / 55.5 | element 6 |
| 12 | -40.971 | 3 | air |  |
| 13 | infinity | 2.4 | 1.51633 / 64.1 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -7.85936E-05 | -2.97477E-08 | 1.76051E-07 |
| 4 | 0 | -3.11411E-04 | 1.63947E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.58 | mm | 0.0183 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 9 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.58 | mm | 0.0183 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 16.5 | mm | 0.066 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.58 | mm | 0.0183 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 4.60078). The
  patent means something else, or the number was misread.
- Stop: the text puts it 2.09 mm in front of surface 5 of the patent. It has its own row here,
  surface 5, and the numbers of the surfaces behind it are one higher than in the patent. The space
  in front of it, d4, is 2.09 mm shorter than printed.
