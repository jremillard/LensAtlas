# Zoom lens, 10 elements, 36 to 36.91 mm, f/3.6 to 4

- lens: US6490101B2/embodiment-3
- source: US6490101B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 36.91
- f_number: 3.6 to 4
- half_field_deg: 44.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide-angle lens system". It has
10 elements and 2 aspheric surfaces. The focal length is 36 to 36.91 mm at f/3.6 to 4, with a half
field of 44.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d19 |
|---|---|---|---|---|---|
| 1 | 36 | 3.6 | 44.8 | 13.534 | 57.798278 |
| 2 | 36.11 | 3.65 | 44.8 | 12.588 | 57.841333 |
| 3 | 36.91 | 4 | 44.8 | 5.792 | 58.158437 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.118 | 2 | 1.7725 / 49.6 | element 1 |
| 2 | 24.26 | 7.882 | air |  |
| 3 | 40.987 | 2 | 1.72916 / 54.7 | element 2 |
| 4 | 18.147 | 12.696 | air | asphere |
| 5 | 40.861 | 5.059 | 1.72151 / 29.2 | element 3 |
| 6 | 145.859 | 2.047 | air |  |
| 7 | -668.374 | 8.442 | 1.54072 / 47.2 | element 4 |
| 8 | -25.603 | 7.888 | 1.83481 / 42.7 | element 5 |
| 9 | -378.567 | 0.605 | air |  |
| 10 | -161.531 | 6.75 | 1.51742 / 52.4 | element 6 |
| 11 | -29.941 | d11 | air |  |
| 12 | 27.219 | 5.466 | 1.48749 / 70.2 | element 7 |
| 13 | -80.64 | 1.3 | 1.84666 / 23.8 | element 8 |
| 14 | -260.582 | 4.365 | air |  |
| 15 | infinity | 9.486 | air | stop in the patent, stop |
| 16 | 76.988 | 1.3 | 1.84666 / 23.8 | 15 in the patent, element 9 |
| 17 | 40.749 | 0.881 | air | 16 in the patent |
| 18 | 193.449 | 2.203 | 1.58636 / 60.9 | 17 in the patent, element 10 |
| 19 | -148.734 | d19 | air | 18 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -1 | 1.186E-05 | 4.108E-09 | 9.616E-12 |
| 19 | 0 | 1.32E-05 | 1.544E-08 | 9.317E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 57.8 | mm | 0.231 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 36.11 | mm | 0.144 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 58.75 | mm | 0.235 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 36.91 | mm | 0.148 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.54 | mm | 0.262 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 57.8413),
  `bf_3` (calculated 58.1584). The patent means something else, or the number was misread.
- Misprint corrected: the radius of surface 19 is printed as 148.734 and taken as -148.734. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
