# Zoom lens, 5 elements, 35 to 70 mm, f/5.4 to 8

- lens: US5663836A/embodiment-7
- source: US5663836A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 70
- f_number: 5.4 to 8
- half_field_deg: 31.68 to 17.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system comprising two
lens units". It has 5 elements and 4 aspheric surfaces. The focal length is 35 to 70 mm at f/5.4 to
8, with a half field of 31.68 to 17.15 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 35 | 5.4 | 31.68 | 25.089 | 35.016438 |
| 2 | 49.5 | 6.48 | 23.575 | 12.004 | 43.885898 |
| 3 | 70 | 8 | 17.15 | 2.755 | 56.424283 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 464.324 | 1.82 | 1.834 / 37.16 | element 1 |
| 2 | 19.353 | 4.51 | air | asphere |
| 3 | 25.836 | 2.89 | 1.78472 / 25.68 | element 2 |
| 4 | 64.436 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 10.29 | 7.12 | 1.56873 / 63.16 | element 3, asphere |
| 7 | -13.402 | 1.5 | 1.72342 / 37.95 | element 4 |
| 8 | 453.956 | 5.26 | air |  |
| 9 | -19.639 | 1.8 | 1.72916 / 54.68 | element 5, asphere |
| 10 | -75.209 | d10 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.2759 | -8.538E-06 | -9.5837E-09 | -1.7605E-10 | 0 |
| 6 | -0.5991 | 7.3404E-05 | 6.0455E-07 | 5.2059E-09 | 6.5724E-11 |
| 9 | 0.9469 | -5.7999E-04 | -4.1946E-06 | 8.1235E-08 | -3.5585E-09 |
| 10 | 0.4468 | -3.3489E-04 | 1.6171E-06 | 8.6077E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35 | mm | 0.14 | printed | lens table of Embodiment 7 in text.md |
| ih_1 | image height of the chief ray, magnitude | 31.68 deg, position 1 | 4.895 | mm | 0.0979 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.9 | mm | 0.176 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.4 | mm | 0.226 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 20.7174). The
  patent means something else, or the number was misread.
