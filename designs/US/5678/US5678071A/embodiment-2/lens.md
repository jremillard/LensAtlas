# Zoom lens, 5 elements, 38.624 to 73.123 mm, f/4.23 to 8

- lens: US5678071A/embodiment-2
- source: US5678071A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.624 to 73.123
- f_number: 4.23 to 8
- half_field_deg: 29.25 to 16.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system capable of
shifting image". It has 5 elements and 2 aspheric surfaces. The focal length is 38.624 to 73.123 mm
at f/4.23 to 8, with a half field of 29.25 to 16.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 38.6244 | 4.23 | 29.25 | 11.0342 | 9.348387 |
| 2 | 56.2488 | not given | not given | 4.9424 | 27.07373 |
| 3 | 73.1231 | 8 | 16.6 | 1.8616 | 44.028463 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.2289 | 1.52 | 1.80518 / 25.36 | element 1 |
| 2 | -29.9094 | 0.25 | air |  |
| 3 | 19.3791 | 3.75 | 1.58518 / 30.24 | element 2, asphere |
| 4 | 16.5346 | 3.05 | air |  |
| 5 | 32.1085 | 6.25 | 1.618 / 63.39 | element 3 |
| 6 | -19.4898 | 1.88 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -47.4929 | 3.75 | 1.58518 / 30.24 | element 4, asphere |
| 9 | -40.1809 | 5.97 | air |  |
| 10 | -10.2594 | 1.5 | 1.744 / 44.87 | element 5 |
| 11 | -23.1832 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -4.958E-05 | 2.762E-07 | -9.759E-09 | 5.499E-11 |
| 8 | 0 | 6.367E-05 | 8.47E-08 | 2.768E-09 | 1.735E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.6244 | mm | 0.154 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 56.2488 | mm | 0.225 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 73.1231 | mm | 0.292 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.3896 | mm | 0.0376 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.1614 | mm | 0.109 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 44.1768 | mm | 0.177 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Surface 8: the patent prints two terms C6. The second, 0.2768 x 10^-8, is C8.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 9.34839). The
  patent means something else, or the number was misread.
