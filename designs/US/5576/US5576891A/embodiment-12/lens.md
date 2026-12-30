# Zoom lens, 7 elements, 39.164 to 101.891 mm, f/4.6 to 9.2

- lens: US5576891A/embodiment-12
- source: US5576891A
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.164 to 101.891
- f_number: 4.6 to 9.2
- half_field_deg: 28.3 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
one aspheric surface. The focal length is 39.164 to 101.891 mm at f/4.6 to 9.2, with a half field of
28.3 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 39.164 | 4.6 | 28.3 | 16.37 | 7.370842 |
| 2 | 63.161 | not given | not given | 7.81 | 31.969006 |
| 3 | 101.891 | 9.2 | 12 | 2.5 | 71.972873 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.174 | 2.1 | 1.56732 / 42.84 | element 1 |
| 2 | 32.444 | 1.57 | air |  |
| 3 | -16.985 | 1.5 | 1.835 / 42.98 | element 2 |
| 4 | 16.136 | 4.99 | 1.58913 / 61.25 | element 3 |
| 5 | -19.904 | 0.41 | air | asphere |
| 6 | 58.554 | 3.47 | 1.58313 / 59.46 | element 4 |
| 7 | -19.144 | 0.5 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -54.647 | 2.87 | 1.70154 / 41.15 | element 5 |
| 10 | -20.356 | 2.52 | air |  |
| 11 | -18.634 | 1.5 | 1.7433 / 49.22 | element 6 |
| 12 | -465.225 | 3.59 | air |  |
| 13 | -16.855 | 1.8 | 1.5168 / 64.2 | element 7 |
| 14 | -44.083 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.25251 | 7.80871E-06 | -7.93646E-08 | 2.08897E-09 | 2.16979E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.164 | mm | 0.157 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 63.161 | mm | 0.253 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 101.891 | mm | 0.408 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With the printed aspheric terms of surface 5 the picture is blurred at the longest focal length.
  It is sharp with the sign of A8 or of A10 changed. The printed values stay.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 102.764). The
  patent means something else, or the number was misread.
