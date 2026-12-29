# Zoom lens, 11 elements, 1 to 1.5 mm, f/3.5

- lens: US4159865A/embodiment-v
- source: US4159865A
- example: Embodiment V, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.5
- f_number: 3.5
- half_field_deg: 43 to 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 11 elements and one
aspheric surface. The focal length is 1 to 1.5 mm at f/3.5, with a half field of 43 to 31.7 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d22 |
|---|---|---|---|---|---|
| 1 | 1 | 3.5 | 43 | 0.8937 | 1.516569 |
| 2 | 1.1667 | 3.5 | not given | 0.5403 | 1.664998 |
| 3 | 1.5003 | 3.5 | 31.7 | 0.0687 | 1.962175 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9237 | 0.0958 | 1.62299 / 58.2 | element 1 |
| 2 | 1.064 | 0.5038 | air |  |
| 3 | 4.8376 | 0.1869 | 1.64769 / 33.8 | element 2 |
| 4 | -136.4647 | 0.0002 | air |  |
| 5 | 8.1782 | 0.098 | 1.60311 / 60.7 | element 3, asphere |
| 6 | 0.8397 | 0.442 | air |  |
| 7 | 1.0032 | 0.1293 | 1.744 / 44.7 | element 4 |
| 8 | 1.2349 | d8 | air |  |
| 9 | 2.4038 | 0.0805 | 1.60311 / 60.7 | element 5 |
| 10 | 15.99 | 0.0125 | air |  |
| 11 | 1.5231 | 0.2097 | 1.60311 / 60.7 | element 6 |
| 12 | 7.7188 | 0.1667 | air |  |
| 13 | infinity | 0.2089 | air | stop |
| 14 | 2.5992 | 0.1705 | 1.60311 / 60.7 | element 7 |
| 15 | -1.5457 | 0.0704 | air |  |
| 16 | -0.8976 | 0.1284 | 1.62004 / 36.7 | element 8 |
| 17 | 1.6837 | 0.0786 | air |  |
| 18 | -5.9445 | 0.0417 | 1.80518 / 25.4 | element 9 |
| 19 | 3.9233 | 0.1242 | 1.713 / 53.9 | element 10 |
| 20 | -1.1987 | 0.0083 | air |  |
| 21 | -6.8214 | 0.1411 | 1.8061 / 40.9 | element 11 |
| 22 | -2.014 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A5 |
|---|---|---|
| 5 | 0 | 3.2484E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment V in text.md |
| f_2 | focal length | position 2 | 1.1667 | mm | 0.006 | printed | lens table of Embodiment V in text.md |
| f_3 | focal length | position 3 | 1.5003 | mm | 0.006 | printed | lens table of Embodiment V in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
