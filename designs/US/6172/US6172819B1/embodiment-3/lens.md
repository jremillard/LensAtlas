# Zoom lens, 7 elements, 29 to 78 mm, f/4.1 to 10.5

- lens: US6172819B1/embodiment-3
- source: US6172819B1
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 78
- f_number: 4.1 to 10.5
- half_field_deg: 30.1 to 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 7
elements and one aspheric surface. The focal length is 29 to 78 mm at f/4.1 to 10.5, with a half
field of 30.1 to 12.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d14 |
|---|---|---|---|---|---|
| 1 | 29 | 4.1 | 30.1 | 7.68 | 8.215658 |
| 2 | 50 | 7 | 18.9 | 3.85 | 25.567686 |
| 3 | 78 | 10.5 | 12.5 | 1.96 | 48.56245 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.733 | 1.7 | 1.54475 / 46.1 | element 1 |
| 2 | 93.173 | 0.99 | air |  |
| 3 | -10.251 | 1 | 1.84999 / 36 | element 2 |
| 4 | -87.853 | 0.9 | air |  |
| 5 | 2055.322 | 2.53 | 1.5 / 63.7 | element 3 |
| 6 | -9.755 | 0.1 | air |  |
| 7 | 35.305 | 2.91 | 1.59773 / 48.9 | element 4 |
| 8 | -7.262 | 1.2 | 1.83999 / 42.4 | element 5 |
| 9 | -14.482 | 1 | air |  |
| 10 | infinity | d10 | air | stop in the patent, stop |
| 11 | -22.608 | 1.92 | 1.58547 / 29.9 | 10 in the patent, element 6, asphere |
| 12 | -14.399 | 3.04 | air | 11 in the patent |
| 13 | -6.9 | 1.5 | 1.804 / 46.6 | 12 in the patent, element 7 |
| 14 | -27.829 | d14 | air | 13 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 2.1331E-04 | 1.6587E-06 | 6.6966E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.2 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.53 | mm | 0.102 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 48.63 | mm | 0.195 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
